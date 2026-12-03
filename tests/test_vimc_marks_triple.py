"""Synthetic regression for explicit MARKS seal and missing declarations."""
from pathlib import Path
import tempfile
import unittest

from openpyxl import Workbook, load_workbook

from manifest_cleaner.engine import load_review, process_manifest
from manifest_cleaner.exporter import build_port_rows, export_port_excel
from manifest_cleaner.carriers.vimc.parsers import parse_marks_container


class MarksTripleTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "source.xlsx"

    def session(self, marks, detail="", heading=""):
        book = Workbook()
        sheet = book.active
        sheet.append(["PARTICULARS FURNISHED BY SHIPPER", "MARKS & NUMBERS", "B/L", "DISCRIPTION OF GOODS"])
        sheet.append(["B/L NO:", marks, "BL-1", heading])
        sheet.append(["1) SHIPPER\n2) CONSIGNEE\n3) SAME AS CONSIGNEE", "", "", detail])
        book.save(self.path)
        book.close()
        return process_manifest(self.path, "VIMC")

    def test_marks_missing_fields_revalidate_and_survive_reopen(self):
        session = self.session("HPPU2003999/20GP/00335")
        record = session.records[0]
        self.assertEqual((record["Container_No"], record["Size_Type"], record["Seal_No"]), ("HPPU2003999", "20GP", "00335"))
        self.assertEqual(record["raw"]["marks_evidence"][0]["col"], 1)
        self.assertEqual(record["raw"]["marks_evidence"][0]["raw"], "HPPU2003999/20GP/00335")
        findings = [i for i in session.validate() if i.get("record_id") == record["record_id"]]
        self.assertEqual([(i["code"], i["severity"]) for i in findings], [("VIMC_MARKS_REQUIRED", "warning")])
        self.assertEqual(session.metadata["coverage"]["unresolved_fragments"], 1)
        columns, rows = build_port_rows(session)
        for name in ("F/E", "TL hàng", "Hàng hóa", "Loại hàng", "Loại hàng "):
            self.assertIn(rows[0][columns.index(name)], ("", None))
        path = Path(self.tmp.name) / "output.xlsx"
        export_port_excel(session, path)
        book = load_workbook(path, data_only=True)
        sheet = book["Sheet1"]
        headers = [cell.value for cell in sheet[1]]
        for name in ("F/E", "TL hàng", "Hàng hóa", "Loại hàng", "Loại hàng "):
            self.assertIn(sheet.cell(2, headers.index(name) + 1).value, (None, ""))
        book.close()
        review = Path(self.tmp.name) / "review.json"
        session.save_review(review)
        resumed = load_review(review)
        self.assertEqual([i["code"] for i in resumed.validate() if i["severity"] == "warning"], ["VIMC_MARKS_REQUIRED"])
        self.assertEqual(build_port_rows(resumed), (columns, rows))
        rid = record["record_id"]
        session.update_record(rid, {"FE_Status": "F"}, "Nguồn xác nhận F")
        self.assertEqual([i["code"] for i in session.validate() if i["severity"] == "error"], ["MISSING_WEIGHT"])
        with self.assertRaises(ValueError):
            build_port_rows(session)
        session.save_review(review)
        resumed = load_review(review)
        self.assertEqual(resumed.records[0]["Seal_No"], "00335")
        self.assertEqual([i["code"] for i in resumed.validate() if i["severity"] == "error"], ["MISSING_WEIGHT"])
        resumed.update_record(rid, {"FE_Status": "E"}, "Nguồn xác nhận E")
        self.assertFalse([i for i in resumed.validate() if i["severity"] == "error"])
        self.assertEqual(len(build_port_rows(resumed)[1]), 1)

    def test_explicit_empty_heading_does_not_require_weight(self):
        session = self.session("HPPU2003999/20GP/00335", heading="SOC EMPTY")
        record = session.records[0]
        self.assertEqual((record["FE_Status"], record["Weight_Value"], record["Confidence"]), ("E", None, 100))
        self.assertEqual(session.metadata["coverage"]["unresolved_fragments"], 0)
        self.assertFalse([i for i in session.validate() if i["severity"] == "error"])
        self.assertEqual(len(build_port_rows(session)[1]), 1)

    def test_full_requires_weight_and_can_export_after_correction(self):
        session = self.session("HPPU2003999/20GP/00335")
        record = session.records[0]
        session.update_record(record["record_id"], {"FE_Status": "F", "Weight_Value": 20}, "Nguồn xác nhận F và trọng lượng")
        self.assertFalse([i for i in session.validate() if i["severity"] == "error"])
        self.assertEqual(len(build_port_rows(session)[1]), 1)

    def test_invalid_fe_cannot_export(self):
        session = self.session("HPPU2003999/20GP/00335")
        session.update_record(session.records[0]["record_id"], {"FE_Status": "X"}, "Kiểm thử dữ liệu không hợp lệ")
        self.assertIn("INVALID_FE", [i["code"] for i in session.validate() if i["severity"] == "error"])
        with self.assertRaises(ValueError):
            build_port_rows(session)

    def test_explicit_marks_seal_fills_blank_detail_but_conflict_blocks(self):
        session = self.session("HPPU2003999/20GP/00335", "HPPU2003999 20GP 25 STEEL")
        self.assertEqual(session.records[0]["Seal_No"], "00335")
        self.assertFalse(any(i["code"] == "VIMC_MARKS_SEAL_CONFLICT" for i in session.validate()))
        session = self.session("HPPU2003999/20GP/00335", "HPPU2003999 00444 20GP 25 STEEL")
        self.assertEqual(session.records[0]["Seal_No"], "00444")
        self.assertTrue(any(i["code"] == "VIMC_MARKS_SEAL_CONFLICT" and i["severity"] == "error" for i in session.validate()))
        with self.assertRaises(ValueError):
            build_port_rows(session)

    def test_extra_or_unknown_slash_fields_do_not_become_seals(self):
        for value in ("HPPU2003999/20GP/00335/extra", "HPPU2003999/99ZZ/00335"):
            self.assertIsNone(parse_marks_container(value)[0]["seal_no"])

    def test_container_shaped_seal_and_adjacent_container(self):
        marks = parse_marks_container("HPPU2003999/20GP/ABCD1234567 HPPU2003998/40GP")
        self.assertEqual([(m["container_no"], m["seal_no"]) for m in marks], [("HPPU2003999", "ABCD1234567"), ("HPPU2003998", None)])
        session = self.session("HPPU2003999/20GP/ABCD1234567")
        self.assertEqual(len(session.records), 1)
        self.assertEqual(session.records[0]["Seal_No"], "ABCD1234567")

    def test_competing_marks_sizes_remain_blocking_without_detail(self):
        for first_size, second_size, expected in (
            ("20GP", "40GP", "VIMC_MARKS_SIZE_CONFLICT"),
            ("40HC", "40RF", "VIMC_MARKS_SIZE_CONFLICT"),
            ("99ZZ", "20GP", "UNKNOWN_SIZE_TYPE"),
            (None, "20GP", "VIMC_SIZE_MISSING"),
        ):
            with self.subTest(first_size=first_size, second_size=second_size):
                first_mark = f"HPPU2003999/{first_size}/00335" if first_size else "HPPU2003999"
                session = self.session(f"{first_mark}\nHPPU2003999/{second_size}/00335", heading="LADEN")
                record, = session.records
                self.assertEqual([mark["size_type"] for mark in record["raw"]["marks_evidence"]],
                                 [first_size, second_size])
                self.assertIn(expected, [i["code"] for i in session.validate() if i["severity"] == "error"])
                with self.assertRaises(ValueError):
                    build_port_rows(session)


if __name__ == "__main__":
    unittest.main()
