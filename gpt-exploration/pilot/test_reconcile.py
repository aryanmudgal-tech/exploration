import io
from datetime import date
from pathlib import Path
import tempfile
import unittest

from reconcile import Sample, compare, load_samples, run


def initial(label, day=1):
    return Sample("test", "1", date(2025, 1, day), label)


class ReplayTests(unittest.TestCase):
    follow = Sample("retest", "2", date(2025, 1, 2), "X 1")

    def test_formatting_only(self):
        self.assertEqual(compare(self.follow, [initial("x1")])[0], "unique label")

    def test_do_not_merge_two_fixtures(self):
        reason, candidates = compare(self.follow, [initial("X1 SPRAY"), initial("X1 SINK")])
        self.assertEqual((reason, len(candidates)), ("qualifier missing", 2))

    def test_duplicate_abstains(self):
        self.assertEqual(compare(self.follow, [initial("X 1"), initial("X1")])[0],
                         "duplicate label")

    def test_unverified_alias(self):
        self.assertEqual(compare(self.follow, [initial("XS1")])[0], "prefix differs")

    def test_ignore_numbers_containing_query_and_future_records(self):
        self.assertEqual(compare(self.follow, [initial("X11"), initial("X1", 3)]),
                         ("no candidate", []))

    def test_duplicate_container(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "bad.csv"
            file.write_text("document,container_id,collected,sample_id\n"
                            "A,001,2025-01-02,Z1\nA,001,2025-01-03,Z2\n")
            with self.assertRaises(ValueError):
                load_samples(file)

    def test_snapshot(self):
        rows = load_samples(Path(__file__).with_name("samples.csv"))
        self.assertEqual(run(rows, io.StringIO()), (540, 7, 0, {
            "unique label": 3, "qualifier missing": 1, "prefix differs": 3}))


if __name__ == "__main__":
    unittest.main()
