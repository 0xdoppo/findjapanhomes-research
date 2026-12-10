"""Offline release checks only; source-workbook reproduction remains separate."""
from pathlib import Path
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import csv, hashlib, io, json, re, sys
ROOT = Path(__file__).resolve().parent

def validate_csv(raw, resource, verify_hash=True):
    def require(condition, message):
        if not condition:
            raise ValueError(message)
    if verify_hash:
        require(resource["hash"] == "sha256:" + hashlib.sha256(raw).hexdigest(), "Release CSV SHA-256 mismatch")
        require(resource["bytes"] == len(raw), "Release CSV byte count mismatch")
    table = list(csv.reader(io.StringIO(raw.decode("utf-8"))))
    fields = resource["schema"]["fields"]
    names = [f["name"] for f in fields]
    require(table and table[0] == names, "CSV header/order differs from descriptor")
    require(len(table) == 49, "Expected 48 data rows")
    seen = set()
    counts = [n for n in names if n.endswith("_estimate")]
    for index, values in enumerate(table[1:], 2):
        require(len(values) == len(names), f"Row {index}: wrong field count")
        row = dict(zip(names, values))
        for field in fields:
            name = field["name"]; value = row[name]; limits = field["constraints"]
            require(value != "", f"Row {index}: missing {name}")
            if "enum" in limits:
                require(value in limits["enum"], f"Row {index}: unexpected {name}")
            if field["type"] in ("integer", "number"):
                require(bool(re.fullmatch(r"-?\d+" if field["type"] == "integer" else r"\d+\.\d{2}", value)), f"Row {index}: invalid numeric {name}")
                try: number = Decimal(value)
                except InvalidOperation: raise ValueError(f"Row {index}: invalid decimal {name}")
                require(number.is_finite(), f"Row {index}: non-finite {name}")
                if "minimum" in limits: require(number >= limits["minimum"], f"Row {index}: {name} below minimum")
                if "maximum" in limits: require(number <= limits["maximum"], f"Row {index}: {name} above maximum")
        code = row["geography_code"]
        require(code not in seen, f"Row {index}: duplicate geography")
        seen.add(code)
        require(int(row["source_row"]) == (10 if code == "JP" else 10 + int(code)), f"Row {index}: source row mismatch")
        total = int(row["total_dwellings_estimate"]); vacant = int(row["vacant_dwellings_estimate"])
        require(total > 0 and 0 < vacant <= total, f"Row {index}: inconsistent totals")
        require(all(int(row[n]) <= vacant for n in counts if n not in ("total_dwellings_estimate", "vacant_dwellings_estimate")), f"Row {index}: vacancy category exceeds total")
        residual = vacant - sum(int(row[n]) for n in ("secondary_dwellings_estimate", "rental_vacancies_estimate", "for_sale_vacancies_estimate", "other_vacancies_estimate"))
        require(residual == int(row["rounded_category_residual"]), f"Row {index}: rounded residual mismatch")
        for name, numerator, denominator in [("vacancy_pct_of_all_dwellings", vacant, total), ("for_sale_pct_of_vacant_dwellings", int(row["for_sale_vacancies_estimate"]), vacant), ("for_sale_pct_of_all_dwellings", int(row["for_sale_vacancies_estimate"]), total)]:
            expected = (Decimal(numerator) * 100 / denominator).quantize(Decimal(".01"), rounding=ROUND_HALF_UP)
            require(Decimal(row[name]) == expected, f"Row {index}: ratio/denominator mismatch for {name}")
    require(seen == set(fields[0]["constraints"]["enum"]), "Geography coverage mismatch")
    return {"status": "pass", "rows": 48, "ratios": 144, "release_hash_checked": verify_hash, "scope": "release bytes and internal consistency only; not independent verification of the government workbook"}

def main():
    package = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    resource = package["resources"][0]
    path = (ROOT / resource["path"]).resolve()
    if not path.is_relative_to(ROOT): raise ValueError("Resource must stay inside this repository")
    print(json.dumps(validate_csv(path.read_bytes(), resource)))

if __name__ == "__main__":
    try: main()
    except (ValueError, KeyError, OSError, UnicodeError) as error:
        print(str(error), file=sys.stderr); sys.exit(1)
