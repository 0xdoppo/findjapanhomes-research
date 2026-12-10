from pathlib import Path
import zipfile,xml.etree.ElementTree as E,csv,json,hashlib,re
from decimal import Decimal,ROUND_HALF_UP
R=Path(__file__).resolve().parent
source=R/"nagano-2023-overview.xlsx"
expected=json.loads((R/"source.json").read_text(encoding="utf-8"))["excel"]["sha256"]
if hashlib.sha256(source.read_bytes()).hexdigest()!=expected:
 raise SystemExit("Source workbook hash mismatch; no output generated. Use the exact version recorded in source.json.")
z=zipfile.ZipFile(R/'nagano-2023-overview.xlsx');N={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
strings=[]
for si in E.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',N):
 direct=si.find('s:t',N);strings.append(direct.text if direct is not None else ''.join(t.text or ''for t in si.findall('s:r/s:t',N)))
def cells(sheet):
 out={}
 for c in E.fromstring(z.read('xl/worksheets/sheet%d.xml'%sheet)).findall('.//s:sheetData/s:row/s:c',N):
  v=c.find('s:v',N);val=v.text if v is not None else '';out[c.get('r')]=strings[int(val)]if c.get('t')=='s'and val else val
 return out
c=cells(2);ref=cells(1);assert '\u58f2\u5374' in c['J7'] and '\u8cc3\u8cb8'in c['I7'] and '\u4e8c\u6b21'in c['G7'];rows=[];audit=[]
def pct(n,d):return str((Decimal(n)*100/Decimal(d)).quantize(Decimal('.01'),rounding=ROUND_HALF_UP))
for r in range(10,58):
 code='JP'if r==10 else '%02d'%(r-10);name=c['B%d'%r];vals={k:int(c[k+str(r)])for k in ['C','F','G','H','I','J','K']};assert vals['F']<=vals['C'] and all(v>=0 for v in vals.values());secondary=vals['G']+vals['H'];residual=vals['F']-sum(vals[k]for k in ['G','H','I','J','K']);assert abs(residual)<=200
 rr=r-7;assert int(ref['C%d'%rr])==vals['C'] and int(ref['F%d'%rr])==vals['F'];assert abs(int(ref['I%d'%rr])-secondary)<=100
 row={'geography_code':code,'geography_label_ja':name,'survey_date':'2023-10-01','total_dwellings_estimate':vals['C'],'vacant_dwellings_estimate':vals['F'],'secondary_dwellings_estimate':secondary,'rental_vacancies_estimate':vals['I'],'for_sale_vacancies_estimate':vals['J'],'other_vacancies_estimate':vals['K'],'rounded_category_residual':residual,'vacancy_pct_of_all_dwellings':pct(vals['F'],vals['C']),'for_sale_pct_of_vacant_dwellings':pct(vals['J'],vals['F']),'for_sale_pct_of_all_dwellings':pct(vals['J'],vals['C']),'source_sheet':'reference2','source_row':r};rows.append(row)
 audit.append({'code':code,'total_cell':'C'+str(r),'vacant_cell':'F'+str(r),'for_sale_cell':'J'+str(r),'secondary_cells':['G'+str(r),'H'+str(r)],'crosscheck_sheet':'reference1','crosscheck_row':rr})
assert len(rows)==48 and len({x['geography_code']for x in rows})==48
with(R/'vacancy-stock-2023-v1.csv').open('w',encoding='utf-8',newline='')as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(R/'cell-audit.json').write_text(json.dumps(audit,indent=2));(R/'results.json').write_text(json.dumps({'status':'pass','rows':48,'source_sha256':hashlib.sha256((R/'nagano-2023-overview.xlsx').read_bytes()).hexdigest(),'csv_sha256':hashlib.sha256((R/'vacancy-stock-2023-v1.csv').read_bytes()).hexdigest(),'checks':['explicit_source_headers','48_unique_geographies','nonnegative_integers_vacant_le_total','rounding_residual_bounded','independent_reference1_totals_vacancies_secondary_crosscheck','derived_shares_fixed_named_denominators'],'national':rows[0],'nagano':rows[20],'deployed':False},ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'rows':len(rows),'national':rows[0],'nagano':rows[20]},ensure_ascii=True))
