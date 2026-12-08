import unittest

from core import clean_records, process_record, process_records


class CoreTests(unittest.TestCase):
    def test_normalization_and_duplicates(self):
        self.assertEqual(
            clean_records([" Demo1@Example.Invalid ", "", "demo1@example.invalid"]),
            ["demo1@example.invalid"],
        )

    def test_nonfixture_is_ignored(self):
        self.assertEqual(clean_records(["other@example.invalid"]), [])

    def test_empty_input(self):
        self.assertEqual(process_records([]), [])

    def test_status_and_rows(self):
        rows = process_records(["demo1@example.invalid", "demo3@example.invalid"])
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[0]["Status"], "Present")
        self.assertEqual(rows[2]["Status"], "Unknown")

    def test_unknown_not_confused_with_absent(self):
        self.assertTrue(all(row["Status"] == "Unknown" for row in process_record("missing@example.invalid")))


if __name__ == "__main__":
    unittest.main()
