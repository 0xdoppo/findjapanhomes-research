# Data dictionary

One row per published geography; units are estimated dwelling units, not buildings, people, transactions or current listings.

- geography_code: JP=nation;01–47=prefecture codes, not municipality codes.
- geography_label_ja: original geography label from reference2.
- survey_date:2023-10-01, not sale freshness.
- total_dwellings_estimate: all dwellings(C).
- vacant_dwellings_estimate: vacant dwellings(F).
- secondary_dwellings_estimate: sum of two secondary subcategories(G+H).
- rental_vacancies_estimate: classified for rental(I).
- for_sale_vacancies_estimate: classified for sale(J).
- other_vacancies_estimate: remaining vacant category(K).
- rounded_category_residual: F minus(G+H+I+J+K), retained, not adjusted.
- vacancy_pct_of_all_dwellings:100*F/C.
- for_sale_pct_of_vacant_dwellings:100*J/F.
- for_sale_pct_of_all_dwellings:100*J/C.
- source_sheet: reference2, original workbook tab.
- source_row: original row10–57; corresponding reference1row is source_row minus7.

Percentage fields round half-up to2decimals; original count rounding/sample error remain. Do not reuse cached workbook percentage columns as though denominators were guaranteed identical. Interpret zero/missing categories only as documented; do not infer availability or nonresident eligibility.
