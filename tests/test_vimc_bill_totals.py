"""Regression coverage for VIMC declarations corroborated by a bill total."""
from collections import Counter
from pathlib import Path
import tempfile
import unittest

from openpyxl import Workbook

from manifest_cleaner.engine import load_review, process_manifest
from manifest_cleaner.exporter import build_port_rows


HEADER = ("PARTICULARS FURNISHED BY SHIPPER", "MARKS & NUMBERS", "B/L", "DESCRIPTION OF GOODS")
PARTY = "1) TEST SHIPPER\n2) TEST CONSIGNEE"
DRY = "DEMU1234567 123456 20DC STEEL 20000"
CUBE = "DEMU1234568 123457 40HC STEEL 20000"
REEFER = "DEMU1234569 123458 40RE EMPTY 4000"
TANK = "DEMU1234570 123459 20TK EMPTY 2000"


class VimcBillTotalsTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def process(self, *bills):
        path = self.root / "manifest.xlsx"
        workbook = Workbook()
        sheet = workbook.active
        sheet.append(HEADER)
        for index, (marks, details) in enumerate(bills, 1):
            sheet.append(("B/L NO:", marks, f"BL-{index}", ""))
            sheet.append((PARTY, "", "", ""))
            for detail in details:
                sheet.append(("", "", "", detail))
        workbook.save(path)
        workbook.close()
        return process_manifest(path, "VIMC")

    def test_continued_mixed_total_and_dry_synonym_are_bill_scoped(self):
        session = self.process(
            ("", [DRY, CUBE, "TOTAL; 01X20GP+", "01X40HC,\nSOC."]),
            ("", [DRY, "TOTAL; 01X20GP, COC"]),
            ("", [CUBE]),
        )
        self.assertEqual(Counter(
            (record["raw"].get("ownership_total", {}).get("owner"), record["Operator"])
            for record in session.records
        ), {("SOC", "SVM"): 2, ("COC", "VMC"): 1, (None, "VMC"): 1})
        self.assertEqual({record["FE_Status"] for record in session.records}, {"F"})
        evidence = session.records[0]["raw"]["ownership_total"]
        self.assertEqual(evidence["declared_sizes"], {"20GP": 1, "40HC": 1})
        self.assertEqual([(source["source_row"], source["source_line"]) for source in evidence["source_spans"]],
                         [(6, 1), (7, 1), (7, 2)])

    def test_empty_reefer_needs_both_marks_and_bill_count(self):
        session = self.process(("DEMU1234569/40RF\nDEMU1234570/20TK",
                                [REEFER, TANK, "TOTAL: 01X40RF+01X20TK, SOC"]))
        record, tank = session.records
        self.assertEqual((record["Size_Type"], record["Physical_ISO_Size"], record["VTOS_Size"],
                          record["FE_Status"], record["Weight_Value"], record["Operator"]),
                         ("40RF", "42R1", "40RH", "E", 4.0, "SVM"))
        self.assertEqual(record["raw"]["size_type"], "40RE")
        self.assertEqual(record["raw"]["weight"], "4000")
        self.assertEqual(record["raw"]["marks_evidence"][0]["size_type"], "40RF")
        evidence = record["raw"]["reefer_total_evidence"]
        self.assertEqual((evidence["source_row"], evidence["source_column"], evidence["declared_sizes"]),
                         (6, 4, {"40RF": 1, "20TK": 1}))
        self.assertEqual(tank["Operator"], "SVM")
        self.assertEqual([(item["code"], item["severity"]) for item in session.validate()],
                         [("VIMC_REEFER_SIZE_REVIEW", "warning")])
        review_path = self.root / "review.json"
        session.save_review(review_path)
        self.assertEqual(build_port_rows(load_review(review_path)), build_port_rows(session))

    def test_unverified_reefer_source_stays_unmapped_and_blocks_export(self):
        for marks, detail, total in (
            ("", REEFER, "TOTAL: 01X40RF, SOC"),
            ("DEMU1234569/40RF", REEFER, "TOTAL: 02X40RF, SOC"),
            ("DEMU1234569/40RF\nDEMU1234569/40HC", REEFER, "TOTAL: 01X40RF, SOC"),
            ("DEMU1234569/40RF", REEFER.replace("EMPTY", "FISH"), "TOTAL: 01X40RF, SOC"),
            ("DEMU1234569/40RF", REEFER, "TOTAL: 01X40RF, SOC LADEN"),
        ):
            with self.subTest(marks=marks, detail=detail, total=total):
                session = self.process((marks, [detail, total]))
                record, = session.records
                self.assertEqual(record["Size_Type"], "40RE")
                self.assertNotIn("reefer_total_evidence", record["raw"])
                with self.assertRaises(ValueError):
                    build_port_rows(session)

    def test_conflicting_explicit_ownership_requires_review(self):
        for lines in (
            [DRY.replace("STEEL", "STEEL COC"), "TOTAL: 01X20GP, SOC"],
            [DRY, "TOTAL: 01X20GP, SOC/COC"],
            [DRY, "TOTAL: 01X20GP, SOC", "TOTAL: 01X20GP, COC"],
        ):
            with self.subTest(lines=lines):
                session = self.process(("", lines))
                record, = session.records
                self.assertIn("ownership_conflict", record["raw"])
                self.assertNotIn("ownership_total", record["raw"])
                self.assertIn(("VIMC_OWNERSHIP_CONFLICT", "error"),
                              {(item["code"], item["severity"]) for item in session.validate()})
                with self.assertRaises(ValueError):
                    build_port_rows(session)
