"""Export acceptance tests: preview parity, paired files and disk failures.

The test inputs are temporary workbooks. Existing output bytes are deliberately
distinct so an interrupted overwrite cannot pass by merely leaving *a* file.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
import zipfile

from openpyxl import load_workbook

from manifest_cleaner import exporter
from manifest_cleaner.engine import process_manifest
from scripts.create_samples import CREATORS, create_vimc


# Transcribed from the Port TOS form Manifest/Vtos.xlsx (roadmap MC3), not from the exporter.
TOS_HEADERS = ["Xác nhận", "ĐTTT", "Số lượng", "Số BL", "Số Container", "Hãng khai thác", "Kích cỡ",
               "Kích cỡ ISO", "F/E", "TL hàng", "VGM", "Nhóm TL", "Số niêm chì", "Số niêm chì 1",
               "Cảng xếp", "Cảng dỡ", "Cảng đích", "Phương Án", "Phương Án ", "Phương Thức Giao Nhận",
               "Phương Thức Giao Nhận ", "Chủ hàng", "Loại hàng", "Loại hàng ", "Hàng hóa", "CLASS",
               "UNNO", "Nhiệt độ", "Vent", "Vent_Unit", "Cntr Class", "CntrClass", "Hàng nội/ngoại",
               "Hàng nội/ngoại ", "Ghi chú", "OOG_TOP", "OOG_LEFT", "OOG_RIGHT", "OOG_BACK",
               "OOG_FRONT", "Term", "Số thứ tự", "Transist", "Cảng chuyển", "Cảng giao nhận",
               "Chỉ dẫn xếp dỡ"]
# The app view shared by every carrier: TOS order, plus STT and Ghi chú shown only in the app.
# The exported workbook is the template's Excel Table: the 46 headers plus a blank Column1.
TOS_EXPORT_HEADERS = TOS_HEADERS + ["Column1"]
APP_COLUMNS = ["STT", "Số lượng", "Số BL", "Số Container", "Hãng khai thác", "Kích cỡ", "Kích cỡ ISO",
               "F/E", "TL hàng", "Số niêm chì", "Số niêm chì 1", "Chủ hàng", "Loại hàng", "Loại hàng ",
               "Hàng hóa", "Ghi chú"]
# Operator decision 2026-11-26: fixed on every data row, written literally so a silent change fails.
FIXED = {"Phương Án": "NTAU", "Phương Án ": "NHẬP TÀU", "Phương Thức Giao Nhận": "TAU-BAI",
         "Phương Thức Giao Nhận ": "GIAO NHẬN TÀU <=> BÃI", "CntrClass": "IMPORT", "Hàng nội/ngoại ": "HÀNG NỘI"}
YELLOW, WARNING_FILL, EMPTY_FILL = "FFFF00", "FFF4D8", "DAEEF3"


def fill_of(cell):
    """Static fill colour of an exported cell, or None."""
    return cell.fill.fgColor.rgb[-6:] if cell.fill and cell.fill.fill_type == "solid" else None


class Export110Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.outputs = self.root / "outputs"
        self.outputs.mkdir()

    def session(self, carrier="VIMC"):
        source = CREATORS[carrier](self.root / f"{carrier}_input.xlsx")
        return process_manifest(source, carrier)

    @staticmethod
    def output_rows(path):
        book = load_workbook(path, data_only=False)
        try:
            sheet = book[exporter.SHEET_NAME]
            headers = [cell.value for cell in sheet[1]]
            rows = [dict(zip(headers, (cell.value for cell in cells))) for cells in sheet.iter_rows(min_row=2)]
            return headers, rows
        finally:
            book.close()

    @staticmethod
    def custom_properties(path):
        with zipfile.ZipFile(path) as archive:
            root = ET.fromstring(archive.read("docProps/custom.xml"))
        return {item.attrib["name"]: next(iter(item)).text for item in root}

    def assert_preview_equal(self, preview, actual):
        """Compare the app view with an exported TOS row. STT and Ghi chú stay in the app only."""
        preview = {k: v for k, v in preview.items() if k not in {"STT", "Ghi chú"}}
        if "Xác nhận" in actual:
            self.assertIsNone(actual.get("Ghi chú"))
            actual = {k: v for k, v in actual.items() if k in preview}
        self.assertEqual(set(preview), set(actual))
        for field, expected in preview.items():
            # Excel blank strings round-trip as None; they have the same empty
            # import meaning. Numbers remain numeric and are compared exactly.
            if expected == "" and actual[field] is None:
                continue
            self.assertEqual(actual[field], expected, field)

    def seed_outputs(self, name="manifest.xlsx", *, excel=True, review=True):
        path = self.outputs / name
        sidecar = path.with_suffix(".review.json")
        before = {}
        if excel:
            before[path] = b"previous Excel output bytes"
            path.write_bytes(before[path])
        if review:
            before[sidecar] = b'{"previous":"review output"}'
            sidecar.write_bytes(before[sidecar])
        return path, sidecar, before

    def assert_old_pair_preserved(self, before, paths):
        for path in paths:
            if path in before:
                self.assertEqual(path.read_bytes(), before[path], str(path))
            else:
                self.assertFalse(path.exists(), str(path))

    def test_seal_export_preserves_verbatim_text_with_excel_reference_only(self):
        session = self.session()
        rid = session.records[0]["record_id"]
        seal = " =ab-001  /  xy/02 "
        session.update_record(rid, {"Seal_No": seal}, "Chép đúng khai báo seal")
        session.base_issues.append({"code": "SEAL_LEGACY_RULE", "severity": "warning", "record_id": rid})
        self.assertFalse(any(issue["code"] == "SEAL_LEGACY_RULE" for issue in session.validate()))
        output = exporter.export_port_excel(session, self.outputs / "seal.xlsx")
        book = load_workbook(output)
        try:
            sheet = book[exporter.SHEET_NAME]
            for col in ("M", "N"):
                self.assertEqual(sheet[f"{col}2"].value, seal)
                self.assertEqual(sheet[f"{col}2"].data_type, "s")
            # Ghi chú stays blank in the file; the app still shows the note.
            self.assertIsNone(sheet["AI2"].value)
            columns, rows, _ = exporter.preview_port_rows(session)
            self.assertIn("⚠️ Seal không hợp lệ", rows[0][columns.index("Ghi chú")])
            self.assertEqual(fill_of(sheet["M2"]), YELLOW)
            self.assertIsNone(fill_of(sheet["N2"]))
            self.assertIsNone(fill_of(sheet["E2"]))
            self.assertEqual(len(sheet.conditional_formatting), 0)
        finally:
            book.close()

    def test_vimc_numeric_seals_keep_leading_zeros_without_length_warning(self):
        session = self.session("VIMC")
        for seal in ("00335", "000335"):
            with self.subTest(seal=seal):
                session.update_record(session.records[0]["record_id"], {"Seal_No": seal}, "Đối chiếu seal")
                columns, rows, _ = exporter.preview_port_rows(session)
                self.assertEqual(rows[0][columns.index("Số niêm chì")], seal)
                self.assertNotIn(exporter.SEAL_REFERENCE_NOTE, rows[0][columns.index("Ghi chú")])

    def test_vosco_excel_keeps_numeric_weight_and_uses_general_display(self):
        session = self.session("VOSCO")
        record, = session.records
        for weight in (9, 16.055, 12.123456):
            with self.subTest(weight=weight):
                session.update_record(record["record_id"], {"Weight_Value": weight}, "Đối chiếu trọng lượng")
                output = exporter.export_port_excel(session, self.outputs / "weight.xlsx", overwrite=True)
                with open(output, "rb") as stream:
                    book = load_workbook(stream)
                    cell = book.active["J2"]
                    self.assertEqual((cell.value, cell.data_type, cell.number_format), (weight, "n", "General"))
                    book.close()

    def test_excel_identifier_color_and_notes_follow_reference_and_verification(self):
        for carrier, show_seal in (("VOSCO", True), ("VIMC", False), ("VINAFCO", False)):
            with self.subTest(carrier=carrier):
                session = self.session(carrier)
                record, = session.records
                rid = record["record_id"]
                session.update_record(rid, {"Seal_No": "0064556"}, "Đối chiếu dữ liệu mẫu")
                message = "Số container cần đối chiếu."
                session.base_issues.append({"code": "TEST_CONTAINER_WARNING", "severity": "warning",
                                            "message": message, "field": "Container_No", "record_id": rid})
                target = self.outputs / f"{carrier}.xlsx"
                for seal_verified in (False, True):
                    if seal_verified:
                        session.update_record(rid, {}, "Đã xem seal gốc", verified_fields=["Seal_No"])
                    exporter.export_port_excel(session, target, overwrite=seal_verified)
                    book = load_workbook(target)
                    try:
                        sheet = book.active
                        seal_cell, container_cell = "M2", "E2"
                        expected_seal = show_seal and not seal_verified
                        self.assertEqual(sheet[seal_cell].value, "0064556")
                        self.assertEqual(sheet[seal_cell].data_type, "s")
                        columns, rows, _ = exporter.preview_port_rows(session)
                        note = rows[0][columns.index("Ghi chú")]
                        self.assertIn(message, note)
                        self.assertEqual("⚠️ Seal không hợp lệ" in note, expected_seal)
                        self.assertIsNone(sheet["AI2"].value)
                        highlighted = {cell.coordinate for cell in sheet[2] if fill_of(cell) == YELLOW}
                        expected_highlights = {container_cell} | ({seal_cell} if expected_seal else set())
                        self.assertEqual(highlighted, expected_highlights)
                    finally:
                        book.close()

    def test_excel_highlights_active_warning_rows_without_changing_cells(self):
        source = create_vimc(self.root / "warnings.xlsx", extra_lines=(
            "DEMU0000004 001234 40RF 4.3 SOC RF EMPTY",
            "DEMU0000005 001237 40HC 25 THEP",
        ))
        fixture = load_workbook(source)
        fixture.active["D3"] = None
        fixture.save(source)
        fixture.close()
        session = process_manifest(source, "VIMC")
        message = "Cảnh báo đầy đủ để đối chiếu."
        for record in session.records[:2]:
            session.base_issues.append({"code": "TEST_ROW_WARNING", "severity": "warning",
                                        "message": message, "record_id": record["record_id"]})
        output = self.outputs / "warnings.xlsx"
        for verified in (False, True):
            with self.subTest(verified=verified):
                if verified:
                    session.acknowledge_record(session.records[0]["record_id"], "Đã xem nguồn")
                exporter.export_port_excel(session, output, overwrite=verified)
                book = load_workbook(output)
                try:
                    sheet = book.active
                    self.assertEqual(len(sheet.conditional_formatting), 0)
                    # Static fills sort with their rows. Warning beats empty; the whole TOS row is filled.
                    for column in ("A", "J", "AI", "AT"):
                        self.assertEqual(fill_of(sheet[f"{column}2"]), None if verified else WARNING_FILL)
                        self.assertEqual(fill_of(sheet[f"{column}3"]), WARNING_FILL)
                        self.assertIsNone(fill_of(sheet[f"{column}4"]))
                    self.assertIsNone(fill_of(sheet["AU2"]))
                    self.assertEqual(sheet["I3"].value, "E")
                    self.assertEqual(sheet["M3"].value, "001234")
                    self.assertEqual(sheet["J3"].value, 4.3)
                    self.assertIsNone(sheet["AI3"].value)
                    columns, rows, _ = exporter.preview_port_rows(session)
                    self.assertEqual(rows[1][columns.index("Ghi chú")], message)
                    self.assertIn(rows[2][columns.index("Ghi chú")], (None, ""))
                    self.assertEqual([cell.value for cell in sheet[1]], TOS_EXPORT_HEADERS)
                finally:
                    book.close()

    def test_excel_notes_apply_to_this_row_and_retain_current_field_reasons(self):
        session = process_manifest(create_vimc(self.root / "notes.xlsx",
                       extra_lines=("DEMU0000004 001237 40HC 25 THEP",)), "VIMC")
        rid = session.records[0]["record_id"]
        session.base_issues.append({"code": "FILE_NOTE", "message": "Kiểm tổng hợp", "severity": "warning"})
        session.base_issues.append({"code": "TRACE", "message": "Dấu vết", "record_id": rid, "severity": "info"})
        session.update_record(rid, {"Seal_No": "123"}, "lần đầu")
        session.update_record(rid, {"Seal_No": "00123"}, "theo chứng từ mới", verified_fields=["Description"])
        path = exporter.export_port_excel(session, self.outputs / "notes.xlsx")
        headers, exported = self.output_rows(path)
        self.assertTrue(all(row["Ghi chú"] is None for row in exported))
        self.assertNotIn("Độ chính xác (%)", headers)
        columns, rows, _ = exporter.preview_port_rows(session)
        rows = [dict(zip(columns, row)) for row in rows]
        note = rows[0]["Ghi chú"]
        for expected in ("Đã sửa Số niêm chì", "Đã đối chiếu Hàng hóa", "theo chứng từ mới"):
            self.assertIn(expected, note)
        for unrelated in ("Kiểm tổng hợp", "Dấu vết", "lần đầu"):
            self.assertNotIn(unrelated, note)
        self.assertIn(rows[1]["Ghi chú"], (None, ""))
        self.assertTrue(any(i["code"] == "FILE_NOTE" for i in session.review_data()["current_issues"]))

    def test_preview_matches_actual_tos_export_all_carriers(self):
        for carrier in CREATORS:
            for status in ("F", "E"):
                with self.subTest(carrier=carrier, status=status):
                    session = self.session(carrier)
                    record = session.records[0]
                    session.update_record(record["record_id"], {
                        "Size_Type": "40GP", "Weight_Value": 16.055 if status == "F" else 3,
                        "FE_Status": status, "Description": "REVIEWED GOODS" if status == "F" else "REVIEWED EMPTY NOTE",
                    }, "Đối chiếu dữ liệu để kiểm tra preview và file import")
                    preview = exporter.preview_record_for_export(session, record)
                    self.assertEqual(list(preview), APP_COLUMNS)
                    path = exporter.export_port_excel(session, self.outputs / f"{carrier}_{status}.xlsx")
                    headers, rows = self.output_rows(path)
                    self.assertEqual(headers, TOS_EXPORT_HEADERS)
                    self.assertEqual(len(rows), 1)
                    self.assert_preview_equal(preview, rows[0])
                    self.assertEqual({key: value for key, value in rows[0].items()
                                      if key not in APP_COLUMNS and value is not None}, FIXED)
                    self.assertEqual(preview["TL hàng"], (16.055 if carrier == "VOSCO" else 16.06) if status == "F" else 3)
                    self.assertEqual(preview["Hàng hóa"], "EMPTY" if status == "E" and carrier != "VOSCO" else record["Description"])

    def test_preview_quantity_and_sequence_follow_active_records(self):
        source = create_vimc(self.root / "multiple.xlsx", extra_lines=(
            "ABCU1234567 001236 20GP 21 RICE", "ABCU7654321 001237 20GP 22 STEEL",
        ))
        session = process_manifest(source, "VIMC")
        session.set_excluded(session.records[1]["record_id"], True, "Dòng nằm ngoài phạm vi cần xuất")
        path = exporter.export_port_excel(session, self.outputs / "multiple.xlsx")
        _, rows = self.output_rows(path)
        self.assertEqual(len(rows), 2)
        for position, (record, actual) in enumerate(zip(session.active_records(), rows), 1):
            preview = exporter.preview_record_for_export(session, record)
            self.assertEqual(preview["STT"], position)
            self.assertEqual(preview["Số lượng"], 2)
            self.assert_preview_equal(preview, actual)

    def test_bundle_links_excel_and_review_v2_to_same_session(self):
        for carrier in CREATORS:
            with self.subTest(carrier=carrier):
                session = self.session(carrier)
                session.update_record(session.records[0]["record_id"], {"Cleaned_Consignee_Name_For_Output": "VERIFIED CONSIGNEE"}, "Kiểm tra biên bản đối chiếu đi cùng file xuất")
                path = self.outputs / f"{carrier}_bundle.xlsx"
                result = exporter.export_port_bundle(session, path)
                self.assertEqual(result["excel"], path.resolve())
                self.assertEqual(result["review"], path.with_suffix(".review.json").resolve())
                data = json.loads(result["review"].read_text(encoding="utf-8"))
                self.assertEqual(data["format"], "manifest-cleaner-review-v2")
                self.assertEqual(data["schema_version"], 2)
                self.assertEqual(data["metadata"]["session_id"], session.metadata["session_id"])
                self.assertEqual(data["corrections"], session.corrections)
                receipt = data["metadata"]["last_export"]
                self.assertEqual(receipt["session_id"], session.metadata["session_id"])
                self.assertEqual(receipt["excel_path"], str(path.resolve()))
                self.assertEqual(receipt["review_path"], str(result["review"]))
                self.assertEqual(receipt["excel_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
                properties = self.custom_properties(path)
                self.assertEqual(properties["session_id"], data["metadata"]["session_id"])
                self.assertEqual(properties["source_sha256"], session.metadata["source_sha256"])
                self.assertEqual(properties["carrier"], carrier)
                self.assertEqual(properties["app_version"], data["app_version"])
                self.assertEqual(properties["export_form"], "TOS_TEMPLATE47")
                self.assertEqual(self.output_rows(path)[0], TOS_EXPORT_HEADERS)

    def test_existing_either_output_blocks_without_overwrite_and_preserves_both(self):
        session = self.session()
        for index, (excel, review) in enumerate(((True, False), (False, True), (True, True))):
            with self.subTest(excel=excel, review=review):
                path, sidecar, before = self.seed_outputs(f"existing_{index}.xlsx", excel=excel, review=review)
                with self.assertRaises(FileExistsError):
                    exporter.export_port_bundle(session, path)
                self.assert_old_pair_preserved(before, (path, sidecar))

    def test_explicit_overwrite_replaces_both_outputs(self):
        session = self.session()
        path, sidecar, before = self.seed_outputs()
        result = exporter.export_port_bundle(session, path, overwrite=True)
        self.assertNotEqual(path.read_bytes(), before[path])
        self.assertNotEqual(sidecar.read_bytes(), before[sidecar])
        self.assertEqual(len(self.output_rows(path)[1]), 1)
        data = json.loads(sidecar.read_text(encoding="utf-8"))
        self.assertEqual(data["metadata"]["session_id"], session.metadata["session_id"])
        self.assertEqual(result["review"], sidecar.resolve())

    def test_excel_filename_matching_old_backup_name_keeps_new_content_and_receipt(self):
        session = self.session()
        path = self.outputs / "previous_0.xlsx"
        exporter.export_port_bundle(session, path)
        session.update_record(session.records[0]["record_id"], {"Seal_No": "009999"},
                              "Đối chiếu seal mới trước khi ghi đè bộ file")
        result = exporter.export_port_bundle(session, path, overwrite=True)
        _, rows = self.output_rows(path)
        data = json.loads(result["review"].read_text(encoding="utf-8"))
        self.assertEqual(rows[0]["Số niêm chì"], "009999")
        self.assertEqual(data["records"][0]["Seal_No"], "009999")
        self.assertEqual(data["metadata"]["last_export"]["excel_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
        properties = self.custom_properties(path)
        self.assertEqual(properties["source_sha256"], data["metadata"]["source_sha256"])
        self.assertEqual(properties["session_id"], data["metadata"]["session_id"])

    def test_custom_review_name_matching_old_backup_name_keeps_pair_consistent(self):
        session = self.session()
        path = self.outputs / "port.xlsx"
        sidecar = self.root / "separate_evidence" / "previous_1.json"
        exporter.export_port_bundle(session, path, review_path=sidecar)
        session.update_record(session.records[0]["record_id"], {"Seal_No": "008888"},
                              "Đối chiếu seal mới cho bản đối chiếu ở thư mục khác")
        result = exporter.export_port_bundle(session, path, review_path=sidecar, overwrite=True)
        self.assertEqual(result["review"], sidecar.resolve())
        _, rows = self.output_rows(path)
        data = json.loads(sidecar.read_text(encoding="utf-8"))
        self.assertEqual(rows[0]["Số niêm chì"], "008888")
        self.assertEqual(data["records"][0]["Seal_No"], "008888")
        self.assertEqual(data["metadata"]["last_export"]["excel_sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
        self.assertEqual(data["metadata"]["last_export"]["review_path"], str(sidecar.resolve()))
        properties = self.custom_properties(path)
        self.assertEqual(properties["source_sha256"], data["metadata"]["source_sha256"])
        self.assertEqual(properties["session_id"], data["metadata"]["session_id"])

    def test_excel_only_mode_does_not_create_sidecar(self):
        session = self.session()
        path = self.outputs / "excel_only.xlsx"
        result = exporter.export_port_bundle(session, path, include_review=False)
        self.assertEqual(result["excel"], path.resolve())
        self.assertIsNone(result["review"])
        self.assertTrue(path.is_file())
        self.assertFalse(path.with_suffix(".review.json").exists())

    def test_json_staging_write_failure_preserves_existing_pair(self):
        session = self.session()
        path, sidecar, before = self.seed_outputs()
        with patch("manifest_cleaner.engine.json.dump", side_effect=OSError("TEST_JSON_WRITE_DENIED")):
            with self.assertRaises(Exception) as caught:
                exporter.export_port_bundle(session, path, overwrite=True)
        self.assertIn("TEST_JSON_WRITE_DENIED", str(caught.exception))
        self.assert_old_pair_preserved(before, (path, sidecar))

    def test_json_staging_write_failure_does_not_leave_new_excel(self):
        session = self.session()
        path, sidecar, before = self.seed_outputs(excel=False, review=False)
        with patch("manifest_cleaner.engine.json.dump", side_effect=OSError("TEST_JSON_WRITE_DENIED")):
            with self.assertRaises(Exception):
                exporter.export_port_bundle(session, path)
        self.assert_old_pair_preserved(before, (path, sidecar))

    def test_commit_failure_on_either_file_restores_previous_pair(self):
        session = self.session()
        for target in ("excel", "review"):
            with self.subTest(target=target):
                path, sidecar, before = self.seed_outputs(f"replace_{target}.xlsx")
                failed_path = path if target == "excel" else sidecar
                original_replace = os.replace
                injected = []

                def fail_once(source, destination):
                    if Path(destination).resolve() == failed_path.resolve() and not injected:
                        injected.append(True)
                        raise PermissionError("TEST_COMMIT_DENIED")
                    return original_replace(source, destination)

                with patch("manifest_cleaner.exporter.os.replace", side_effect=fail_once):
                    with self.assertRaises(Exception):
                        exporter.export_port_bundle(session, path, overwrite=True)
                self.assertEqual(injected, [True], "Commit failure injection did not reach the output path")
                self.assert_old_pair_preserved(before, (path, sidecar))

    def test_sidecar_commit_failure_removes_new_excel(self):
        session = self.session()
        path, sidecar, before = self.seed_outputs(excel=False, review=False)
        original_replace = os.replace
        injected = []

        def fail_sidecar(source, destination):
            if Path(destination).resolve() == sidecar.resolve():
                injected.append(True)
                raise PermissionError("TEST_NEW_SIDECAR_DENIED")
            return original_replace(source, destination)

        with patch("manifest_cleaner.exporter.os.replace", side_effect=fail_sidecar):
            with self.assertRaises(Exception):
                exporter.export_port_bundle(session, path)
        self.assertTrue(injected)
        self.assert_old_pair_preserved(before, (path, sidecar))

    def test_failed_rollback_reports_partial_result_and_recovery_location(self):
        session = self.session()
        path, sidecar, before = self.seed_outputs("rollback_failure.xlsx")
        original_replace = os.replace
        excel_committed = []

        def fail_commit_and_rollback(source, destination):
            destination = Path(destination).resolve()
            if destination == sidecar.resolve():
                raise PermissionError("TEST_SIDECAR_COMMIT_DENIED")
            if destination == path.resolve():
                if excel_committed:
                    raise PermissionError("TEST_EXCEL_ROLLBACK_DENIED")
                result = original_replace(source, destination)
                excel_committed.append(True)
                return result
            return original_replace(source, destination)

        with patch("manifest_cleaner.exporter.os.replace", side_effect=fail_commit_and_rollback):
            with self.assertRaises(Exception) as caught:
                exporter.export_port_bundle(session, path, overwrite=True)
        preserved = all(p.exists() and p.read_bytes() == before[p] for p in (path, sidecar))
        if not preserved:
            message = str(caught.exception).lower()
            self.assertRegex(message, r"khôi phục|phục hồi|rollback|partial|một phần")
            # A caller must be told where the surviving recovery files are,
            # not just that the OS returned PermissionError.
            recovery_dirs = [p for p in self.outputs.iterdir() if p.is_dir()]
            self.assertTrue(recovery_dirs, message)
            self.assertTrue(any(p.name.lower() in message for p in recovery_dirs), message)
            backup_bytes = [p.read_bytes() for d in recovery_dirs for p in d.rglob("*") if p.is_file()]
            self.assertIn(before[path], backup_bytes)

    def test_changed_source_blocks_export_without_touching_existing_outputs(self):
        session = self.session()
        source = Path(session.metadata["source_path"])
        book = load_workbook(source)
        book.active.cell(1, 1, "SOURCE WAS CHANGED AFTER IMPORT")
        book.save(source)
        book.close()
        path, sidecar, before = self.seed_outputs()
        with self.assertRaises(ValueError) as caught:
            exporter.export_port_bundle(session, path, overwrite=True)
        self.assertTrue("thay đổi" in str(caught.exception).lower() or getattr(caught.exception, "code", None) == "source_changed")
        self.assert_old_pair_preserved(before, (path, sidecar))

    def test_formula_like_values_are_literal_text_in_bundle(self):
        for carrier in CREATORS:
            for index, literal in enumerate(('=HYPERLINK("https://example.invalid","text")', "+1+2", "-1+2", "@SUM(A1:A2)")):
                with self.subTest(carrier=carrier, literal=literal):
                    session = self.session(carrier)
                    record = session.records[0]
                    session.update_record(record["record_id"], {"Description": literal, "Cleaned_Consignee_Name_For_Output": "https://example.invalid/owner"}, "Giữ nguyên văn dữ liệu người dùng nhập")
                    path = self.outputs / f"literal_{carrier}_{index}.xlsx"
                    result = exporter.export_port_bundle(session, path)
                    book = load_workbook(result["excel"], data_only=False)
                    try:
                        sheet = book[exporter.SHEET_NAME]
                        headers = [cell.value for cell in sheet[1]]
                        cargo = sheet.cell(2, headers.index("Hàng hóa") + 1)
                        party = sheet.cell(2, headers.index("Chủ hàng") + 1)
                        self.assertEqual(cargo.value, literal)
                        self.assertEqual(cargo.data_type, "s")
                        self.assertIsNone(cargo.hyperlink)
                        self.assertEqual(party.data_type, "s")
                        self.assertIsNone(party.hyperlink)
                    finally:
                        book.close()


if __name__ == "__main__":
    unittest.main()
