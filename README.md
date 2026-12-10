# Find Japan Homes research

Reproducible, aggregate-only research accompanying [Find Japan Homes](https://findjapanhomes.com/). Operated by Crosscall Labs; this is our own research distribution, not an independent endorsement. FJH is a property research/search platform, not a licensed brokerage.

## Vacancy is not sale supply

[Download the48-rowCSV](vacancy-stock-2023/vacancy-stock-2023-v1.csv) · [Dictionary](vacancy-stock-2023/DATA-DICTIONARY.md) · [Buyer explanation](https://findjapanhomes.com/guides/cheap-akiya-in-japan#vacancy-not-sale-supply)

The2023Housing and Land Survey estimated9,001,600vacant dwellings in Japan;326,200were classified for sale(3.62%ofvacancies). Nagano Prefecture's corresponding fraction was2,900/208,500(1.39%). These are dated sample-survey stock classifications, not current listings, completed transactions or overseas-buyer eligibility. The48rows cover Japan and47prefectures; do not sum overlapping national/prefecture rows. New/used dwellings and multiple building types are included, not only detached akiya.

### Source, license and adaptations

Adapted by Find Japan Homes from Nagano Prefecture,2023Housing and Land Survey Results Overview, reference2. [Original catalogue](https://tokei.pref.nagano.lg.jp/statistics/27214.html), [workbook](https://tokei.pref.nagano.lg.jp/statistics-info/statistics_download?pid=27214&type=excel), [reuse terms](https://tokei.pref.nagano.lg.jp/terms-service), [CC BY4.0](https://creativecommons.org/licenses/by/4.0/). Source retrievedDecember10,2026; source.json records hashes and exact times.

Adaptations: selected official aggregate count columns, English field labels and recalculated ratios with named denominators. Sampling error and rounded counts remain; component sums need not equal totals. Percentages are arithmetic to2decimals, not extra precision or statistically significant differences. No raw households, individual properties, addresses, original official charts/logos or private application code are distributed. This is not a government publication or endorsement.

### Reproduce

Download the original workbook yourself; verify its SHA256against source.json, then place it in vacancy-stock-2023/as nagano-2023-overview.xlsx. Run Python3 build.py and verify-independent.py from that directory. Standard library only. The generator cross-checks totals against a second workbook table. The separate verifier checks240numeric cells and144ratios with exact rational arithmetic. Original-source files are not bundled. No automated refresh or live availability guarantee.

Version1.0.0,December10,2026. No DOI assigned. AI assisted drafting/code was used; the operator is responsible for the source selection, limitations and published result. No paid placement or reciprocal links requested.
