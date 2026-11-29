"""Headless VOSCO import adapter.

The input grammar and port mappings come from the operational VOSCO app.
No carrier detection or vessel-name routing is performed here.
"""
from __future__ import annotations

from collections import Counter
from decimal import Decimal
import math
from pathlib import Path
import re
from typing import NamedTuple

import pandas as pd

from ...common import (
    is_explicit_empty, issue, normalize_text, parse_weight, read_workbook,
    text_value,
)
from .. import CARRIER_PROFILES
from .mappings import (
    REEFER_EMPTY_TARE_REFERENCE_TONS, SAFETY_MARGIN_TONS, SIZE_TO_VTOS, TANK_TARE_WEIGHTS_TONS, TARE_WEIGHTS_TONS,
    TANK_WEIGHT_WARNING_RANGE,
)
from .parsers import get_vtos_size, is_valid_bl, parse_container_line
from .processors import (
    CONTAINER_HEADER_PATTERNS, clean_consignee_name, clean_description_text, classify_description_lines,
    determine_fe, get_cargo_type, match_descriptions_with_confidence,
    refine_description_column, validate_container_info_description,
)

# Zero-based positions of the established VOSCO worksheet layout.
COL_MARKER, COL_PARTY, COL_BL, COL_CONTAINER, COL_DESCRIPTION, COL_WEIGHT = (
    0, 1, 5, 10, 14, 18
)
PARTY_FIELDS = {"(S)": "Shipper", "(C)": "Consignee", "(N)": "Notify"}
BL_HEADERS = {
    "B/L", "BL", "B/L NO", "BL NO", "BILL OF LADING",
    "BILL OF LADING NO", "B/L NUMBER", "BL NUMBER", "SO BL", "SO B/L",
}
WEIGHT_HEADERS = {"WEIGHT", "GROSS WEIGHT", "TRONG LUONG", "KGS", "TONS"}
_CARRIER = CARRIER_PROFILES["VOSCO"]
_ADJACENT_CONTAINER = re.compile(r"^[A-Z]{4}\d{7}(?:/[A-Z0-9-]*)?\s+\d{2}[A-Z0-9]{1,4}(?:-[CS])?$", re.I)
_FOOTER_MARKER = re.compile(r"(?:TOTAL|GRAND TOTAL|TONG CONG|TONG SO)(?:\s*[:=]\s*.*|\s+\d.*)?")


def _cell(row, column):
    return text_value(row[column]) if column < len(row) else ""


def _bl_heading(value):
    return normalize_text(value).rstrip(".: ") in BL_HEADERS


def _is_container_header(line):
    value = line.strip().upper()
    # A candidate in a labelled line must not disappear as a header.
    if re.search(r"\b[A-Z]{4}\d{7}(?![A-Z0-9])", value):
        return False
    return (
        value in CONTAINER_HEADER_PATTERNS
        or value in {"CONTAINER", "CONTAINER NO", "CONTAINER NO.", "CONTAINER/SEAL NO."}
        or ("CONTAINER" in value and not re.match(r"^[A-Z]{4}\d", value))
        or bool(re.match(r"^(?:TOTAL|TONG)\b", normalize_text(value)))
        or bool(re.match(r"^\(?\d+\)?\s*[xX]\s*\d{2}", value))
    )


# Explicit delivery-mode annotations observed in the source container column.
# Treat only complete labels as metadata; malformed/unknown text remains an
# unresolved container candidate, preserving the existing review safeguard.
_DELIVERY_MODE_LABELS = {"DOOR-DOOR", "DOOR/OTI", "OTI/OTI", "OTI/DOOR", "DB-CY", "OTI-CY",
                         "DOOR-CY", "CY-DOOR"}  # DOOR-CY/CY-DOOR: MNF TAU FF2643S, on the B/L row


def _is_delivery_mode(line):
    return line.strip().upper() in _DELIVERY_MODE_LABELS


def _parsed_lines(value):
    """Keep each original container line alongside its parsed record."""
    output = []
    for number, line in enumerate(value.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or _is_container_header(stripped) or _is_delivery_mode(stripped):
            continue
        parsed = parse_container_line(stripped)
        labelled = re.fullmatch(r"CONTAINER\s+(.+)", stripped, re.I)
        if parsed is None and labelled:
            parsed = parse_container_line(labelled.group(1))
            if parsed:
                parsed["_unparsed"] = True  # retain identifier, but require source review
        output.append((number, stripped, parsed))
    return output


def _weight_slots(value, settings):
    """Invalid internal slots remain in position; totals are never assigned."""
    if hasattr(value, "item"):
        value = value.item()
    if isinstance(value, (int, float, Decimal)) and not isinstance(value, bool):
        # Numeric Excel cells are already numbers. The textual locale setting
        # must not turn the native value 1.234 into 1234.
        return [(text_value(value), parse_weight(
            value, default_unit=settings.get("default_weight_unit", "TONS"),
            number_format=settings.get("number_format", "legacy"),
        ))]
    lines = str(value).strip().splitlines() if str(value).strip() else []
    slots = []
    for line in lines:
        normalized = normalize_text(line)
        if normalized.rstrip(".: ") in WEIGHT_HEADERS:
            continue
        if re.match(r"^(?:TOTAL|TONG)(?:\s|:|$)", normalized):
            continue
        slots.append((line, parse_weight(
            line,
            default_unit=settings.get("default_weight_unit", "TONS"),
            number_format=settings.get("number_format", "legacy"),
        )))
    return slots


def _aligned_grid_preamble(line):
    return _is_delivery_mode(line) or line.strip().upper() == "FCL/FCL"


def _aligned_partial_weights(container_cell, description_cell, weight_cell, valid, settings):
    """Recover a contiguous prefix only when three physical line grids agree."""
    if not all(isinstance(cell, str) for cell in (container_cell, description_cell, weight_cell)):
        return None
    container_lines = container_cell.splitlines()
    description_lines = description_cell.splitlines()
    weight_lines = weight_cell.splitlines()
    # This source form has a delivery-mode annotation in physical line 1 and
    # corresponding blank slots in both other cells. Do not guess elsewhere.
    if (not container_lines or not _aligned_grid_preamble(container_lines[0])
            or not description_lines or description_lines[0].strip()
            or not weight_lines or weight_lines[0].strip()):
        return None
    if (len(valid) < 2 or len(container_lines) != len(valid) + 1
            or len({parsed.get("no") for _, _, parsed in valid}) != len(valid)):
        return None
    if any(number != index + 2 or parsed.get("_unparsed")
           for index, (number, _, parsed) in enumerate(valid)):
        return None
    kinds = {item["source_line"]: item["kind"] for item in classify_description_lines(description_cell)}
    if any(kinds.get(number) != "cargo" for number, _, _ in valid):
        return None
    present = weight_lines[1:]
    # Only a contiguous, entirely parseable prefix and missing trailing slots
    # can be associated; blank/interspersed/extra values remain ambiguous.
    if not 0 < len(present) <= len(valid) or any(not line.strip() for line in present):
        return None
    parsed = [parse_weight(line, default_unit=settings.get("default_weight_unit", "TONS"),
                           number_format=settings.get("number_format", "legacy")) for line in present]
    if any(weight is None for weight in parsed):
        return None
    count = len(present)
    return (parsed + [None] * (len(valid) - count),
            present + [""] * (len(valid) - count),
            list(range(2, count + 2)) + [None] * (len(valid) - count))


_WEIGHT_LINE = re.compile(r"^([0-9][0-9.,]*)\s*(TONS?|KGS?)$", re.I)
_TOTAL_LINE = re.compile(r"^(?:TOTAL|TONG CONG)\s*[:=]\s*([0-9][0-9.,]*)(?:\s*(TONS?|KGS?))?$", re.I)
_WEIGHT_UNIT = re.compile(r"TONS?|KGS?", re.I)
_UNITLESS_WEIGHT = re.compile(r"[0-9][0-9.,]*")


class _WeightContinuation(NamedTuple):
    row: int
    cell: str
    weights: list[dict]
    raw_weights: list[str]
    offset: int
    split_weight: dict | None


def _continuation_weights(rows, source_row, context, assigned, assigned_raw, settings):
    """Find a unique same-B/L weight cell, independently checked by total."""
    missing = sum(weight is None for weight in assigned)
    if not missing or not context.get("BL_No") or any(weight is None for weight in assigned[:-missing]):
        return None, []
    # A page break can put just the last prefix weight's unit in the next cell.
    prefix = [line.strip() for line in assigned_raw[:-missing]]
    if not prefix or any(not _WEIGHT_LINE.fullmatch(line) for line in prefix[:-1]):
        return None, []
    split_unit = not _WEIGHT_LINE.fullmatch(prefix[-1])
    if split_unit and not _UNITLESS_WEIGHT.fullmatch(prefix[-1]):
        return None, []
    # Locate the actual start of this occurrence, and reject earlier competing
    # detail in K or adjacent columns. The B/L row may carry a layout label.
    boundary_found = False
    for index in range(source_row - 1, -1, -1):
        row = rows[index]
        bill = _cell(row, COL_BL)
        if any(_cell(row, column) for column in (COL_CONTAINER - 1, COL_CONTAINER + 1)):
            return None, []
        if index != source_row - 1:
            other = _cell(row, COL_CONTAINER)
            if other and not (bill and (_is_container_header(other) or _is_delivery_mode(other))):
                return None, []
        if bill:
            boundary_found = (is_valid_bl(bill) and bill == context["BL_No"]
                              and (index == source_row - 1 or not _cell(row, COL_WEIGHT)))
            break
        if index != source_row - 1:
            marker = _cell(row, COL_MARKER).upper()
            if marker and marker not in PARTY_FIELDS:
                return None, []
            if _cell(row, COL_PARTY) and marker not in PARTY_FIELDS:
                return None, []
            if any(text_value(cell) for column, cell in enumerate(row)
                   if column not in (COL_MARKER, COL_PARTY)):
                return None, []
    if not boundary_found:
        return None, []
    candidates = []
    structurally_ambiguous = False
    for index in range(source_row, len(rows)):
        row = rows[index]
        # Any explicit BL, detail, header, or non-party content closes this
        # occurrence, even if the next BL happens to have the same text.
        marker = _cell(row, COL_MARKER).upper()
        if _cell(row, COL_BL):
            break
        value = row[COL_WEIGHT] if COL_WEIGHT < len(row) else ""
        if text_value(value):
            candidates.append((index + 1, value))
            if any(text_value(cell) for column, cell in enumerate(row) if column != COL_WEIGHT):
                structurally_ambiguous = True
        else:
            if marker and marker not in PARTY_FIELDS:
                structurally_ambiguous = True
            if _cell(row, COL_PARTY) and marker not in PARTY_FIELDS:
                structurally_ambiguous = True
            if any(text_value(cell) for column, cell in enumerate(row)
                   if column not in (COL_MARKER, COL_PARTY)):
                structurally_ambiguous = True
    if structurally_ambiguous or len(candidates) != 1:
        return None, candidates
    row_number, value = candidates[0]
    if not isinstance(value, str):
        return None, candidates
    lines = value.splitlines()
    if any(not line.strip() for line in lines):
        return None, candidates
    split_weight = None
    offset = 0
    if split_unit:
        if not lines or not _WEIGHT_UNIT.fullmatch(lines[0].strip()):
            return None, candidates
        offset = 1
        split_weight = parse_weight(prefix[-1] + " " + lines[0].strip(),
                                    number_format=settings.get("number_format", "legacy"))
        if split_weight is None:
            return None, candidates
        lines = lines[1:]
    # The total may carry its unit on the following physical line.
    if len(lines) not in (missing + 1, missing + 2):
        return None, candidates
    weights = []
    for line in lines[:missing]:
        if not _WEIGHT_LINE.fullmatch(line.strip()):
            return None, candidates
        weight = parse_weight(line, default_unit=settings.get("default_weight_unit", "TONS"),
                              number_format=settings.get("number_format", "legacy"))
        if weight is None:
            return None, candidates
        weights.append(weight)
    total_match = _TOTAL_LINE.fullmatch(lines[missing].strip())
    if not total_match:
        return None, candidates
    unit = total_match.group(2)
    if len(lines) == missing + 2:
        if unit or not _WEIGHT_UNIT.fullmatch(lines[-1].strip()):
            return None, candidates
        unit = lines[-1].strip()
    if not unit:
        return None, candidates
    total = parse_weight(total_match.group(1) + " " + unit,
                         default_unit=settings.get("default_weight_unit", "TONS"),
                         number_format=settings.get("number_format", "legacy"))
    if total is None:
        return None, candidates
    prefix_weights = assigned[:-missing]
    if split_weight:
        prefix_weights[-1] = split_weight
    summed = sum((Decimal(str(weight["value"])) for weight in prefix_weights), Decimal(0))
    summed += sum((Decimal(str(weight["value"])) for weight in weights), Decimal(0))
    if abs(summed - Decimal(str(total["value"]))) > Decimal("0.000001"):
        return None, candidates
    return _WeightContinuation(row_number, value, weights, lines[:missing], offset, split_weight), candidates


def _scan_contexts(rows, sheet, first_data_index=0):
    """Find BL blocks and party markers without assuming sixteen header rows.

    A new, non-header BL value that does not match the VOSCO grammar terminates
    the preceding BL. Its containers remain visible and require correction.
    """
    contexts, parties = [], {}
    current_bl = current_raw_bl = current_group = ""
    collecting = None
    for source_row, row in enumerate(rows, start=1):
        if source_row <= first_data_index:
            contexts.append({"BL_No": "", "raw_bl": "", "Master_BL_Group_ID": ""})
            continue
        raw_bl = _cell(row, COL_BL)
        shifted_bills = [_cell(row, column) for column in (COL_BL - 1, COL_BL + 1)
                         if is_valid_bl(_cell(row, column))]
        if not raw_bl and shifted_bills:
            # Do not inherit a prior bill or attach this row's parties to it.
            current_bl = ""
            current_raw_bl = " / ".join(shifted_bills)
            current_group = f"VOSCO:{sheet}:unparsed-bl:{source_row}"
            collecting = None
        container_cell = _cell(row, COL_CONTAINER)
        marker = _cell(row, COL_MARKER).upper()
        if raw_bl and not _bl_heading(raw_bl):
            if is_valid_bl(raw_bl):
                current_bl = raw_bl
                current_raw_bl = raw_bl
                current_group = f"VOSCO:{sheet}:{raw_bl}"
                collecting = None
            elif current_group or container_cell or marker in PARTY_FIELDS:
                current_bl = ""
                current_raw_bl = raw_bl
                current_group = f"VOSCO:{sheet}:unparsed-bl:{source_row}"
                collecting = None
        if not current_group and (container_cell or marker in PARTY_FIELDS):
            current_group = f"VOSCO:{sheet}:missing-bl:{source_row}"
        if current_group:
            block = parties.setdefault(current_group, {k: [] for k in PARTY_FIELDS.values()})
            party_text = _cell(row, COL_PARTY)
            if marker in PARTY_FIELDS:
                collecting = PARTY_FIELDS[marker]
                # Preserve the original last-declaration behavior within a BL.
                block[collecting] = [party_text] if party_text else []
            elif marker:
                collecting = None
            elif collecting and party_text and not any(
                p for _, _, p in _parsed_lines(container_cell)
            ):
                block[collecting].append(party_text)
            elif any(p for _, _, p in _parsed_lines(container_cell)):
                collecting = None
        contexts.append({
            "BL_No": current_bl,
            "raw_bl": current_raw_bl,
            "Master_BL_Group_ID": current_group,
        })
    return contexts, parties


_DECLARED_QUANTITY = re.compile(r"\((\d+)\)\s*[xX]?\s*(\d{2})['’]?([A-Z0-9]{1,4})", re.I)


def _quantity_audit(rows, contexts, first_data_index):
    """Compare each explicit declaration with its detail row and B/L occurrence."""
    occurrence = 0
    by_occurrence = {}
    occurrences = []
    for index, (row, context) in enumerate(zip(rows, contexts)):
        if index < first_data_index:
            occurrences.append(None)
            continue
        bill = _cell(row, COL_BL)
        if bill and not _bl_heading(bill):
            occurrence += 1
        scope = (occurrence, context["Master_BL_Group_ID"])
        occurrences.append(scope)
        group = by_occurrence.setdefault(scope, {"types": Counter(), "rows": [], "unparsed": False})
        parsed_lines = _parsed_lines(_cell(row, COL_CONTAINER))
        for _, _, parsed in parsed_lines:
            if not parsed or not parsed.get("type"):
                group["unparsed"] = True
            else:
                group["types"][parsed["type"].upper()] += 1
        if parsed_lines:
            group["rows"].append(index + 1)

    findings = {}
    for index, (row, scope) in enumerate(zip(rows, occurrences)):
        if scope is None:
            continue
        description = _cell(row, COL_DESCRIPTION)
        entries = []
        for line_number, line in enumerate(description.splitlines(), 1):
            for match in _DECLARED_QUANTITY.finditer(line):
                kind = (match.group(2) + match.group(3)).upper()
                if is_supported_size_type(kind):
                    entries.append((line_number, int(match.group(1)), kind))
        if not entries:
            continue
        group = by_occurrence[scope]
        declaration_row = index + 1
        detail_row = declaration_row
        row_container = _cell(row, COL_CONTAINER)
        normalized = normalize_text(description)
        grand_total = bool(re.match(r"^GRAND\s+TOTAL\s*[:=]", normalized))
        if not _parsed_lines(row_container):
            previous = [number for number in group["rows"] if number < detail_row]
            if (row_container or not previous
                    or not re.match(r"^(?:GRAND\s+)?(?:TOTAL|TONG CONG)\s*[:=]", normalized)):
                continue
            detail_row = previous[-1]
        declared = Counter()
        for _, count, kind in entries:
            declared[kind] += count
        row_types = Counter(parsed["type"].upper() for _, _, parsed in _parsed_lines(_cell(rows[detail_row - 1], COL_CONTAINER))
                            if parsed and parsed.get("type"))
        lines = sorted({number for number, _, _ in entries})
        location = f"Ô O{declaration_row}, dòng trong ô {', '.join(map(str, lines))}: "

        def add_finding(code, message):
            findings.setdefault(detail_row, []).append({"code": code, "message": location + message,
                "declared": dict(declared), "row_counts": dict(row_types), "bill_counts": dict(group["types"]),
                "quantity_lines": lines, "detail_rows": group["rows"], "declaration_row": declaration_row,
                "grand_total": grand_total})

        if group["unparsed"] or not scope[1]:
            add_finding("DESCRIPTION_QUANTITY_SCOPE_UNCLEAR",
                        "Chưa thể đối chiếu số lượng vì phạm vi B/L hoặc dòng container chưa rõ.")
            continue
        # A plain declaration can describe a row or the whole bill, and may
        # name only one size. A GRAND TOTAL explicitly covers the whole bill.
        row_matches = all(row_types[k] == count for k, count in declared.items())
        bill_matches = all(group["types"][k] == count for k, count in declared.items())
        if grand_total:
            bill_matches = dict(declared) == dict(group["types"])
            if not bill_matches:
                kinds = set(declared) | set(group["types"])
                details = ", ".join(f"{kind}: khai {declared[kind]}, B/L {group['types'][kind]}"
                                    for kind in sorted(kinds))
                add_finding("DESCRIPTION_QUANTITY_MISMATCH",
                            "Tổng B/L khai không khớp (" + details + "); đối chiếu nguồn.")
        elif row_matches and not bill_matches and len(group["rows"]) > 1:
            add_finding("DESCRIPTION_QUANTITY_SCOPE_UNCLEAR",
                        "Số lượng khai khớp dòng này nhưng khác tổng B/L; cần xác định phạm vi khai báo.")
        elif not row_matches and not bill_matches:
            details = ", ".join(f"{kind}: khai {count}, dòng {row_types[kind]}, B/L {group['types'][kind]}"
                                for kind, count in sorted(declared.items()))
            add_finding("DESCRIPTION_QUANTITY_MISMATCH",
                        "Số lượng khai không khớp theo dòng hoặc phạm vi B/L (" + details + "); đối chiếu nguồn.")
    return findings


def is_supported_size_type(size_type, settings=None):
    """Only the operational source-to-port mappings are accepted."""
    return text_value(size_type).upper() in SIZE_TO_VTOS


def refresh_derived_fields(record, settings=None):
    """Recompute port codes after a manual edit; never overwrite F/E or cargo."""
    result = dict(record)
    supported = is_supported_size_type(result.get("Size_Type"), settings)
    result["VTOS_Size"] = get_vtos_size(result.get("Size_Type")) if supported else None
    result["Cargo_Type"] = (
        get_cargo_type(result.get("Size_Type", ""), result.get("FE_Status", ""))
        if supported and result.get("FE_Status") in {"F", "E"} else ""
    )
    if not result.get("Operator"):
        result["Operator"] = _CARRIER.operator(bool(result.get("raw", {}).get("is_soc")))
    return result


def reference_tare(record, settings=None):
    size = text_value(record.get("Size_Type")).upper()
    return TANK_TARE_WEIGHTS_TONS.get(size, TARE_WEIGHTS_TONS.get(size[:2]))


def current_weight_issues(record, settings=None):
    """Derive VOSCO F/E weight findings from current values and saved policy."""
    settings = settings or {}
    kind = record.get("Weight_Kind") or settings.get("weight_kind", _CARRIER.weight_kind)
    raw_value = record.get("Weight_Value")
    try:
        if raw_value is None or isinstance(raw_value, bool):
            return []
        value = float(raw_value)
        if not math.isfinite(value) or value < 0:
            return []
    except (TypeError, ValueError, OverflowError):
        return []
    size = text_value(record.get("Size_Type")).upper()
    fe = text_value(record.get("FE_Status")).upper()
    description = text_value(record.get("Description"))
    found = []

    def add(code, message, *, severity="warning", details=None):
        entry = issue(code, message, severity=severity, record_id=record.get("record_id"),
                      field="FE_Status", source_row=record.get("source_row"),
                      source_sheet=record.get("source_sheet"))
        entry["resolution_fields"] = ["FE_Status", "Weight_Value"]
        entry["details"] = details or {}
        found.append(entry)

    if fe == "E" and is_explicit_empty(description):
        if kind == "cargo" and value > 0:
            add("EMPTY_CARGO_WEIGHT_CONFLICT",
                f"Mô tả ghi EMPTY nhưng trọng lượng hàng là {value:g} tấn (> 0); đối chiếu F/E và trọng lượng.",
                severity="error", details={"weight_tons": value, "threshold_tons": 0, "weight_kind": kind})
        elif kind != "cargo":
            tare = REEFER_EMPTY_TARE_REFERENCE_TONS.get(size)
            if tare is None:
                tare = reference_tare(record)
            if tare is not None and value > tare + SAFETY_MARGIN_TONS:
                threshold = tare + SAFETY_MARGIN_TONS
                add("EMPTY_WEIGHT_CONFLICT",
                    f"Mô tả ghi EMPTY; trọng lượng tổng {value:g} tấn cao hơn ngưỡng đối chiếu {threshold:g} tấn "
                    f"(vỏ tham chiếu {tare:g} + biên {SAFETY_MARGIN_TONS:g}; không phải trọng lượng vỏ thực tế). "
                    "Giữ E và đối chiếu F/E, trọng lượng nguồn.",
                    details={"weight_tons": value, "tare_tons": tare, "margin_tons": SAFETY_MARGIN_TONS,
                             "threshold_tons": threshold, "size_type": size, "weight_kind": kind})
    if kind != "cargo" and fe == "F" and size in TANK_WEIGHT_WARNING_RANGE:
        lower, upper = TANK_WEIGHT_WARNING_RANGE[size]
        if lower <= value <= upper:
            add("TANK_WEIGHT_REVIEW",
                f"Container bồn {size} khai F, trọng lượng tổng {value:g} tấn nằm trong khoảng {lower:g}–{upper:g} tấn; "
                "đối chiếu F/E và trọng lượng nguồn.",
                details={"weight_tons": value, "minimum_tons": lower, "maximum_tons": upper,
                         "size_type": size, "weight_kind": kind})
    return found


def parse_manifest(path, *, settings=None, progress=None):
    """Read one VOSCO file into records, issues and source metadata."""
    settings = dict(settings or {})
    weight_kind = settings.get("weight_kind", _CARRIER.weight_kind)
    if weight_kind not in ("gross", "cargo", "unknown"):
        raise ValueError("weight_kind của VOSCO chỉ nhận gross, cargo hoặc unknown.")
    source_file = Path(path).name
    sheets = read_workbook(path)
    issues, records, source_fragments = [], [], []
    metadata = {
        "carrier": "VOSCO", "adapter_version": "1.1.6", "profile_version": "vosco-1.1.6",
        "source_file": source_file,
        "source_baseline": "e5a78dd0444349990b08992ceb57758aa074dcb8",
        "available_sheets": [name for name, _ in sheets],
        "layout": "VOSCO A/B/F/K/O/S; header rows detected from content",
        "weight_kind": weight_kind,
    }
    if not sheets:
        return {"records": [], "issues": [issue(
            "NO_SHEETS", "Không tìm thấy sheet trong file Excel.", severity="error"
        )], "metadata": metadata}

    selected_name = settings.get("sheet_name")
    if selected_name:
        selected = [entry for entry in sheets if entry[0] == selected_name]
        if not selected:
            return {"records": [], "issues": [issue(
                "SHEET_NOT_FOUND", f"Không tìm thấy sheet đã chọn: {selected_name}.",
                severity="error"
            )], "metadata": metadata}
        sheet, frame = selected[0]
    else:
        # Keep the existing operational contract: use the first sheet.
        sheet, frame = sheets[0]
    metadata["selected_sheet"] = sheet
    metadata["source_sheet"] = sheet
    for other_name, other_frame in sheets:
        if other_name == sheet:
            continue
        if any(
            parsed for row in other_frame.itertuples(index=False, name=None)
            for _, _, parsed in _parsed_lines(_cell(row, COL_CONTAINER))
        ):
            issues.append(issue(
                "ADDITIONAL_MANIFEST_SHEET",
                f"Sheet '{other_name}' cũng có container. Đang xử lý sheet '{sheet}' theo cấu hình VOSCO; cần kiểm tra phạm vi file.",
                source_sheet=other_name,
            ))

    rows = list(frame.itertuples(index=False, name=None))
    first_data_index = next((index for index, row in enumerate(rows)
                             if is_valid_bl(_cell(row, COL_BL))
                             or _cell(row, COL_MARKER).upper() in PARTY_FIELDS
                             or any(parsed or re.match(r"^[A-Z]{3,4}[\s-]*\d", raw, re.IGNORECASE)
                                    for _, raw, parsed in _parsed_lines(_cell(row, COL_CONTAINER)))),
                            len(rows))
    contexts, parties = _scan_contexts(rows, sheet, first_data_index)
    quantity_findings = _quantity_audit(rows, contexts, first_data_index)
    for source_row, row in enumerate(rows, start=1):
        if source_row <= first_data_index or _cell(row, COL_BL):
            continue
        for column in (COL_BL - 1, COL_BL + 1):
            candidate = _cell(row, column)
            if is_valid_bl(candidate):
                entry = issue("VOSCO_SHIFTED_BL_CANDIDATE",
                    f"Có số B/L ngoài cột F tại dòng {source_row}, cột {column + 1}; cần đối chiếu nguồn.",
                    severity="error", source_sheet=sheet, source_row=source_row)
                entry["source_column"] = column + 1
                issues.append(entry)
                source_fragments.append({"source_sheet": sheet, "source_row": source_row,
                    "source_column": column + 1, "text": candidate, "status": "unresolved",
                    "reason": "shifted_bl_candidate"})
    candidate_count = 0
    for source_row, (row, context) in enumerate(zip(rows, contexts), start=1):
        if source_row <= first_data_index:
            continue
        container_cell = _cell(row, COL_CONTAINER)
        description_cell = _cell(row, COL_DESCRIPTION)
        weight_cell = _cell(row, COL_WEIGHT)
        native_weight_value = row[COL_WEIGHT] if COL_WEIGHT < len(row) else ""
        for line_number, raw_line in enumerate(container_cell.splitlines(), start=1):
            if _is_delivery_mode(raw_line):
                source_fragments.append({"source_sheet": sheet, "source_row": source_row,
                    "source_column": COL_CONTAINER + 1, "source_line": line_number,
                    "text": raw_line.strip(), "status": "corroborating",
                    "reason": "delivery_mode_annotation"})
        lines = _parsed_lines(container_cell)
        valid = []
        for number, raw_line, parsed in lines:
            if parsed is None:
                # Keep an editable placeholder in the original position. Do not
                # silently remove the candidate or shift subsequent weights.
                candidate = re.split(r"[\s/]", raw_line, maxsplit=1)[0]
                explicit_soc = bool(re.search(r"-S\s*$", raw_line, re.IGNORECASE))
                parsed = {"no": candidate, "seal": None, "type": None,
                          "operator": _CARRIER.operator(explicit_soc),
                          "is_soc": explicit_soc, "_unparsed": True}
            valid.append((number, raw_line, parsed))
        if not valid:
            continue
        for evidence in classify_description_lines(description_cell):
            if evidence["kind"] not in {"cargo", "blank"}:
                source_fragments.append({
                    "source_sheet": sheet, "source_row": source_row,
                    "source_column": COL_DESCRIPTION + 1, "source_line": evidence["source_line"],
                    "text": evidence["text"], "status": "corroborating" if evidence["kind"] == "quantity" else "ignored",
                    "reason": "description_metadata_" + evidence["kind"],
                })
        candidate_count += len(valid)
        weights = _weight_slots(native_weight_value, settings)
        association_ok = len(weights) == len(valid)
        assigned_weights = [value for _, value in weights] if association_ok else [None] * len(valid)
        assigned_raw_weights = [raw for raw, _ in weights] if association_ok else [""] * len(valid)
        assigned_weight_lines = [None] * len(valid)
        physical_alignment = False
        raw_description = row[COL_DESCRIPTION] if COL_DESCRIPTION < len(row) else ""
        raw_container = row[COL_CONTAINER] if COL_CONTAINER < len(row) else ""
        raw_container_lines = raw_container.splitlines() if isinstance(raw_container, str) else []
        physical_weights = native_weight_value.splitlines() if isinstance(native_weight_value, str) else []
        # If leading slot is blank, an internal blank before a later value must
        # not masquerade as a complete list after the legacy stripping step.
        grid_preamble = bool(raw_container_lines and _aligned_grid_preamble(raw_container_lines[0]))
        internal_gap = bool(grid_preamble and physical_weights and not physical_weights[0].strip()
                            and any(not line.strip() and any(later.strip() for later in physical_weights[i+1:])
                                    for i, line in enumerate(physical_weights[1:], start=1)))
        if not association_ok or internal_gap:
            aligned = _aligned_partial_weights(raw_container, raw_description, native_weight_value, valid, settings)
            if aligned is not None:
                assigned_weights, assigned_raw_weights, assigned_weight_lines = aligned
                physical_alignment = True
                association_ok = True
            elif internal_gap:
                association_ok = False
                assigned_weights = [None] * len(valid)
                assigned_raw_weights = [""] * len(valid)
        continuation = None
        first_missing = len(assigned_weights)
        if physical_alignment and any(weight is None for weight in assigned_weights):
            continuation, continuation_candidates = _continuation_weights(
                rows, source_row, context, assigned_weights, assigned_raw_weights, settings)
            for continuation_row, continuation_cell in continuation_candidates:
                source_fragments.append({"source_sheet": sheet, "source_row": continuation_row,
                    "source_column": COL_WEIGHT + 1, "text": text_value(continuation_cell),
                    "status": "corroborating" if continuation else "unresolved",
                    "reason": "weight_continuation_matched" if continuation else "weight_continuation_ambiguous"})
            if continuation:
                first_missing = next(i for i, value in enumerate(assigned_weights) if value is None)
                assigned_weights[first_missing:] = continuation.weights
                assigned_raw_weights[first_missing:] = continuation.raw_weights
                assigned_weight_lines[first_missing:] = list(range(1 + continuation.offset, len(continuation.weights) + 1 + continuation.offset))
                if continuation.split_weight:
                    assigned_weights[first_missing - 1] = continuation.split_weight
        first_description = clean_description_text(description_cell)
        fe_statuses = [
            determine_fe(first_description, weight, parsed.get("type"), weight_kind=weight_kind)
            for (_, _, parsed), weight in zip(valid, assigned_weights)
        ]
        matches = match_descriptions_with_confidence(
            [parsed for _, _, parsed in valid],
            "\n".join(raw for _, raw, _ in valid), description_cell,
            fe_statuses, bl_no=context["BL_No"],
        )
        row_quantity_findings = quantity_findings.get(source_row, [])
        quantity_mismatch = bool(row_quantity_findings)
        party_block = parties.get(context["Master_BL_Group_ID"], {})
        party_values = {key: "\n".join(party_block.get(key, [])).strip()
                        for key in PARTY_FIELDS.values()}

        for index, ((line_number, raw_line, parsed), weight, raw_weight, match) in enumerate(
            zip(valid, assigned_weights, assigned_raw_weights, matches), start=1
        ):
            record_id = f"VOSCO:{sheet}:{source_row}:{line_number}"
            record_issues = []

            def add(code, message, severity="warning", field=None, resolution_fields=None):
                entry = issue(code, message, severity=severity, record_id=record_id,
                              field=field, source_row=source_row, source_sheet=sheet)
                if resolution_fields:
                    entry["resolution_fields"] = list(resolution_fields)
                record_issues.append(entry)
                issues.append(entry)

            if parsed.get("_unparsed"):
                add("CONTAINER_UNPARSED",
                    f"Chưa đọc được dòng container {line_number}: {raw_line}. Điền/sửa thông tin theo bản gốc hoặc loại dòng có lý do.",
                    "error", "Container_No")
            if not context["BL_No"]:
                add("INVALID_OR_MISSING_BL",
                    f"Số BL thiếu hoặc không đúng mẫu VOSCO: {context['raw_bl'] or '(trống)'}. Container được giữ lại để sửa.",
                    "error", "BL_No")
            if not association_ok:
                add("WEIGHT_ASSOCIATION_AMBIGUOUS",
                    f"Có {len(valid)} container nhưng {len(weights)} dòng trọng lượng. Không tự chia hoặc lặp trọng lượng; cần nhập trọng lượng từng container.",
                    "error", "Weight_Value")
            elif weight is None:
                add("WEIGHT_INVALID", f"Trọng lượng thiếu hoặc không đọc được tại đúng vị trí: {raw_weight or '(trống)' }.",
                    "error", "Weight_Value")
            if not parsed.get("type"):
                add("SIZE_TYPE_MISSING", "Không xác định được kích cỡ container từ dữ liệu gốc.", "error", "Size_Type")
            if match.warning:
                add("DESCRIPTION_REVIEW", match.warning, field="Description")
            for quantity_finding in row_quantity_findings:
                add(quantity_finding["code"], quantity_finding["message"],
                    field="Description", resolution_fields=["Description", "Size_Type"])
                record_issues[-1]["source_row"] = quantity_finding["declaration_row"]
                record_issues[-1]["details"] = {**quantity_finding, "source_column": COL_DESCRIPTION + 1,
                                                 "record_source_row": source_row}
            raw_description = match.description
            description = normalize_text(raw_description)
            description_warning, extracted = validate_container_info_description(description)
            if description_warning:
                add("DESCRIPTION_PACKING_TEXT", description_warning, field="Description")
                if extracted:
                    description = extracted
            fe_status = ("" if parsed.get("_unparsed") else
                         determine_fe(raw_description, weight, parsed.get("type"), weight_kind=weight_kind))
            current_weight_record = {"record_id": record_id, "source_row": source_row, "source_sheet": sheet,
                "Size_Type": parsed.get("type") or "", "Weight_Value": weight["value"] if weight else None,
                "Weight_Kind": weight_kind, "FE_Status": fe_status, "Description": description}
            for weight_finding in current_weight_issues(current_weight_record, settings):
                record_issues.append(weight_finding)
                issues.append(weight_finding)
            if (not parsed.get("_unparsed") and weight
                    and weight_kind == "unknown"
                    and not is_explicit_empty(raw_description)):
                add("FE_WEIGHT_KIND_UNCONFIRMED",
                    "F/E đang theo quy tắc suy luận trọng lượng của mẫu VOSCO. Chưa xác nhận trọng lượng nguồn là hàng hay tổng; cần đối chiếu F/E.",
                    field="FE_Status")
            seal = parsed.get("seal")
            consignee = party_values.get("Consignee", "")
            cleaned_consignee = clean_consignee_name(consignee)
            if not cleaned_consignee:
                add("CONSIGNEE_MISSING", "Thiếu tên chủ hàng; container vẫn được giữ lại.",
                    field="Cleaned_Consignee_Name_For_Output")
            notify = party_values.get("Notify", "")
            if "SAME AS CONSIGNEE" in notify.upper():
                notify = cleaned_consignee or consignee
            from_continuation = index > first_missing
            unit_from_continuation = bool(continuation and continuation.split_weight and index == first_missing)
            total_matched = from_continuation or unit_from_continuation
            weight_source_row = continuation.row if from_continuation else source_row
            source_weight_cell = continuation.cell if from_continuation else native_weight_value
            record = {
                "record_id": record_id, "BL_No": context["BL_No"],
                "Master_BL_Group_ID": context["Master_BL_Group_ID"],
                "Container_No": parsed["no"], "Seal_No": seal or "",
                "Size_Type": parsed.get("type") or "", "Operator": parsed.get("operator"),
                "FE_Status": fe_status, "Weight_Value": weight["value"] if weight else None,
                "Weight_Unit": "TONS" if weight else None,
                "Weight_Kind": weight_kind,
                "Description": description,
                "Shipper": party_values.get("Shipper", ""), "Consignee": consignee,
                "Notify": notify, "Cleaned_Consignee_Name_For_Output": cleaned_consignee,
                "Confidence": min(match.confidence, 50) if quantity_mismatch or parsed.get("_unparsed") else match.confidence,
                "Warning": " | ".join(entry["message"] for entry in record_issues),
                "source_file": source_file, "source_sheet": sheet, "source_row": source_row,
                "raw": {
                    "BL_No": context["raw_bl"], "container_cell": container_cell,
                    "container_line": raw_line, "container_line_number": line_number,
                    "weight_cell": source_weight_cell if from_continuation else weight_cell, "weight_line": raw_weight,
                    "weight_source_row": weight_source_row, "weight_source_column": COL_WEIGHT + 1,
                    "weight_total_source_row": continuation.row if total_matched else None,
                    "weight_total_source_column": COL_WEIGHT + 1 if total_matched else None,
                    "weight_total_source_line": len(continuation.weights) + 1 + continuation.offset if total_matched else None,
                    **({"weight_unit_evidence": {"source_row": continuation.row, "source_column": COL_WEIGHT + 1,
                          "source_line": 1, "text": continuation.cell.splitlines()[0]}} if unit_from_continuation else {}),
                    "weight_source_line": assigned_weight_lines[index - 1],
                    "weight_expected_source_line": line_number if physical_alignment and not from_continuation else None,
                    "weight_alignment": ("continuation_total_matched" if total_matched else "physical_line_matched" if weight else "trailing_source_weight_missing")
                        if physical_alignment else None,
                    "weight_cell_value": source_weight_cell,
                    "weight_source_unit": weight.get("source_unit") if weight else None,
                    "description_cell": description_cell, "matched_description": raw_description,
                    "description_line_evidence": classify_description_lines(description_cell),
                    "description_source_lines": list(match.source_lines),
                    "description_match_type": match.match_type,
                    "Size_Type": parsed.get("type"), "is_soc": parsed.get("is_soc", False),
                    "party_values": dict(party_values),
                    "row_values": [text_value(value) for value in row],
                },
                "rules": ["vosco.fixed-column-blocks", "vosco.party-markers",
                          "vosco.operator-soc-coc", "vosco.port-mappings",
                          f"vosco.description.{match.match_type.lower()}",
                          "weight.normalized-tonnes" if weight else "weight.unresolved",
                          *(["vosco.weight.continuation-total"] if total_matched else
                            ["vosco.weight.physical-line-alignment"] if assigned_weight_lines[index - 1] is not None else []),
                          "fe.explicit-empty" if is_explicit_empty(raw_description) else
                          "fe.cargo-mass-no-tare" if weight_kind == "cargo" else "fe.vosco-legacy-inference"],
            }
            records.append(refresh_derived_fields(record, settings))
            unresolved = parsed.get("_unparsed") or any(entry["severity"] == "error" for entry in record_issues)
            source_fragments.append({
                "source_sheet": sheet, "source_row": source_row,
                "source_column": COL_CONTAINER + 1, "source_line": line_number,
                "text": raw_line, "record_id": record_id,
                "status": "unresolved" if unresolved else "parsed",
                "reason": "unparsed" if parsed.get("_unparsed") else "container_record_requires_review" if unresolved else "container_record",
            })

    # Reuse the established detail boundary and bill blocks while scanning
    # J/L independently. Missing BL or weight does not hide a valid candidate.
    by_source = {(record["source_row"], record["Container_No"]): record for record in records}
    last_detail_row = max((row for row, _ in by_source), default=first_data_index)
    for row_number in range(first_data_index + 1, len(rows) + 1):
        row = rows[row_number - 1]
        if row_number > last_detail_row and any(
            _FOOTER_MARKER.fullmatch(normalize_text(_cell(row, column)))
            for column in (COL_MARKER, COL_BL)
        ):
            break
        if not contexts[row_number - 1]["Master_BL_Group_ID"]:
            continue
        for column in range(len(row)):
            if column == COL_CONTAINER:
                continue
            for line_number, raw_line in enumerate(_cell(row, column).splitlines(), start=1):
                line = raw_line.strip()
                parsed = parse_container_line(line.upper()) if _ADJACENT_CONTAINER.fullmatch(line) else None
                if not parsed or not is_supported_size_type(parsed.get("type")):
                    continue
                linked = by_source.get((row_number, parsed["no"]))
                entry = issue("VOSCO_ADJACENT_CONTAINER_CANDIDATE",
                    f"Có ứng viên container tại dòng {row_number}, cột {column + 1}, ngoài cột K; cần đối chiếu nguồn.",
                    severity="warning" if linked else "error", source_sheet=sheet,
                    source_row=row_number, record_id=linked["record_id"] if linked else None)
                entry["source_column"] = column + 1
                entry["details"] = {"reason": "adjacent_to_container_column", "source_line": line_number}
                issues.append(entry)
                source_fragments.append({"source_sheet": sheet, "source_row": row_number,
                    "source_column": column + 1, "source_line": line_number, "text": line,
                    "record_id": linked["record_id"] if linked else None,
                    "status": "corroborating" if linked else "unresolved",
                    "reason": "adjacent_column_candidate"})

    if records:
        # This is the last transformation used by the operational VOSCO export.
        # It does not replace every E description with EMPTY.
        refined = refine_description_column(pd.DataFrame({
            "Hàng hóa": [record["Description"] for record in records],
            "Kích cỡ": [record["Size_Type"] for record in records],
        }))
        for record, description in zip(records, refined["Hàng hóa"]):
            record["raw"]["description_before_final_refinement"] = record["Description"]
            record["Description"] = description
            record["rules"].append("vosco.final-description-refinement")
    else:
        # Show evidence when a container occurs outside the expected column.
        misplaced = []
        for row_number, row in enumerate(rows, start=1):
            for column, value in enumerate(row, start=1):
                if column == COL_CONTAINER + 1:
                    continue
                if any(parsed for _, _, parsed in _parsed_lines(text_value(value))):
                    misplaced.append(f"dòng {row_number}, cột {column}")
        detail = (" Có mã container ở " + "; ".join(misplaced[:5]) + ".") if misplaced else ""
        issues.append(issue(
            "VOSCO_LAYOUT_NOT_RECOGNIZED",
            "Không tìm thấy container trong cột K của mẫu VOSCO." + detail + " Cần chọn đúng hãng/mẫu hoặc kiểm tra bố cục file.",
            severity="error", source_sheet=sheet,
        ))
    metadata.update({"record_count": len(records), "detected_container_count": candidate_count,
                     "first_container_row": min((r["source_row"] for r in records), default=None),
                     "source_fragments": source_fragments,
                     "coverage_scope": "Candidate container lines in column K, bounded adjacent-column audit and description evidence; parse-time snapshot, not a whole-workbook accuracy measure.",
                     "coverage": {"source_fragments": len(source_fragments),
                                  **{f"{status}_fragments": sum(item["status"] == status for item in source_fragments)
                                     for status in ("parsed", "unresolved", "ignored", "corroborating")}}})
    return {"records": records, "issues": issues, "metadata": metadata}
