from pathlib import Path
import csv,zipfile,xml.etree.ElementTree as E,json,hashlib
from fractions import Fraction
R=Path(__file__).resolve().parent
source=R/"nagano-2023-overview.xlsx"
expected=json.loads((R/"source.json").read_text(encoding="utf-8"))["excel"]["sha256"]
if hashlib.sha256(source.read_bytes()).hexdigest()!=expected:
 raise SystemExit("Source workbook hash mismatch; no output generated. Use the exact version recorded in source.json.")
rows=list(csv.DictReader((R/'vacancy-stock-2023-v1.csv').open(encoding='utf-8')));assert len(rows)==48
z=zipfile.ZipFile(R/'nagano-2023-overview.xlsx');ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}';sheet=E.fromstring(z.read('xl/worksheets/sheet2.xml'));values={c.attrib['r']:c.find(ns+'v').text for c in sheet.iter(ns+'c')if c.find(ns+'v')is not None}
for row in rows:
 r=row['source_row']
 for col,key in [('C','total_dwellings_estimate'),('F','vacant_dwellings_estimate'),('I','rental_vacancies_estimate'),('J','for_sale_vacancies_estimate'),('K','other_vacancies_estimate')]:assert int(values[col+r])==int(row[key])
 for key,n,d in [('vacancy_pct_of_all_dwellings','vacant_dwellings_estimate','total_dwellings_estimate'),('for_sale_pct_of_vacant_dwellings','for_sale_vacancies_estimate','vacant_dwellings_estimate'),('for_sale_pct_of_all_dwellings','for_sale_vacancies_estimate','total_dwellings_estimate')]:assert abs(Fraction(row[key])-100*Fraction(int(row[n]),int(row[d])))<=Fraction(1,200)
 assert int(row['rounded_category_residual'])==int(row['vacant_dwellings_estimate'])-sum(int(row[k])for k in ['secondary_dwellings_estimate','rental_vacancies_estimate','for_sale_vacancies_estimate','other_vacancies_estimate'])
assert rows[0]['for_sale_pct_of_vacant_dwellings']=='3.62'and rows[20]['for_sale_pct_of_vacant_dwellings']=='1.39'
result={'status':'pass','rows':48,'source_numeric_cells_rechecked':240,'derived_ratios_rechecked':144,'method':'Independent direct numeric XML cells; exact rational rounding tolerance, CSV DictReader','deployed':False};(R/'independent-results.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
