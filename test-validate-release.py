from pathlib import Path
import csv, copy, importlib.util, io, json, unittest
R = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("release_checks", R / "validate-release.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
resource = json.loads((R / "datapackage.json").read_text())["resources"][0]
raw = (R / resource["path"]).read_bytes()
rows = list(csv.reader(io.StringIO(raw.decode("utf-8"))))

def encoded(table):
    text = io.StringIO(newline=""); csv.writer(text).writerows(table); return text.getvalue().encode("utf-8")

class CorruptionChecks(unittest.TestCase):
    def test_original_release(self): self.assertEqual(m.validate_csv(raw, resource)["ratios"], 144)
    def test_changed_release_bytes(self):
        with self.assertRaisesRegex(ValueError, "SHA-256"): m.validate_csv(raw + b"\n", resource)
    def test_semantic_failures_without_using_digest_as_shortcut(self):
        cases = [("truncated geography", lambda t: t.pop()), ("duplicate geography", lambda t: t.__setitem__(2, t[1].copy())), ("negative count", lambda t: t[1].__setitem__(3, "-1")), ("fractional count", lambda t: t[1].__setitem__(3, "1.5")), ("changed survey date", lambda t: t[1].__setitem__(2, "2024-10-01")), ("wrong source row", lambda t: t[1].__setitem__(14, "999")), ("wrong named denominator", lambda t: t[1].__setitem__(11, "50.00")), ("rounding erased", lambda t: t[1].__setitem__(9, "199")), ("extra column", lambda t: t[1].append("extra")), ("reordered header", lambda t: t[0].reverse()), ("unknown geography", lambda t: t[1].__setitem__(0, "XX"))]
        for name, mutate in cases:
            with self.subTest(name=name):
                table = copy.deepcopy(rows); mutate(table)
                with self.assertRaises(ValueError): m.validate_csv(encoded(table), resource, verify_hash=False)
    def test_non_byte_identical_semantics_explicitly_not_source_proof(self):
        result = m.validate_csv(encoded(rows), resource, verify_hash=False)
        self.assertFalse(result["release_hash_checked"])
        self.assertIn("not independent", result["scope"])

if __name__ == "__main__": unittest.main()
