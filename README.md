# Find Japan Homes research

Reproducible, aggregate-only research accompanying [Find Japan Homes](https://findjapanhomes.com/). Operated by Crosscall Labs; this is our own research distribution, not an independent endorsement. FJH is a property research/search platform, not a licensed brokerage.

## Vacancy is not sale supply

[Download the 48-row CSV](vacancy-stock-2023/vacancy-stock-2023-v1.csv) · [Dictionary](vacancy-stock-2023/DATA-DICTIONARY.md) · [Buyer explanation](https://findjapanhomes.com/guides/cheap-akiya-in-japan#vacancy-not-sale-supply)

The 2023 Housing and Land Survey estimated 9,001,600 vacant dwellings in Japan; 326,200 were classified for sale (3.62% of vacancies). Nagano Prefecture's corresponding fraction was 2,900 / 208,500 (1.39%). These are dated sample-survey stock classifications, not current listings, completed transactions or overseas-buyer eligibility. The 48 rows cover Japan and 47 prefectures; do not sum overlapping national/prefecture rows. New/used dwellings and multiple building types are included, not only detached akiya.


[Worked buyer research worksheet: Tokyo vs Nagano, with a property evidence template](BUYER-RESEARCH-WORKSHEET.md). Learn why a higher vacancy rate does not necessarily mean more homes you can buy.

### Source, license and adaptations

Adapted by Find Japan Homes from Nagano Prefecture, 2023 Housing and Land Survey Results Overview, reference 2. [Original catalogue](https://tokei.pref.nagano.lg.jp/statistics/27214.html), [workbook](https://tokei.pref.nagano.lg.jp/statistics-info/statistics_download?pid=27214&type=excel), [reuse terms](https://tokei.pref.nagano.lg.jp/terms-service), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source retrieved December 10, 2026; source.json records hashes and exact times.

Adaptations: selected official aggregate count columns, English field labels and recalculated ratios with named denominators. Sampling error and rounded counts remain; component sums need not equal totals. Percentages are arithmetic to 2 decimals, not extra precision or statistically significant differences. No raw households, individual properties, addresses, original official charts/logos or private application code are distributed. This is not a government publication or endorsement.

### Reproduce

Download the original workbook yourself; verify its SHA-256 against source.json, then place it in vacancy-stock-2023/ as nagano-2023-overview.xlsx. Run Python 3 build.py and verify-independent.py from that directory. Standard library only. Both scripts enforce the recorded workbook SHA-256 before reading data or writing outputs. The generator cross-checks totals against a second workbook table. The separate verifier checks 240 numeric cells and 144 ratios with exact rational arithmetic. Original-source files are not bundled. No automated refresh or live availability guarantee.

Version 1.0.1, December 10, 2026. No DOI assigned. AI assisted drafting/code was used; the operator is responsible for the source selection, limitations and published result. No paid placement or reciprocal links requested.

## Reuse the source-labelled chart

![Vacancy is not sale supply: 2023 survey for-sale classifications represented 3.62% of estimated vacancies in Japan and 1.39% in Nagano Prefecture. Historical sampled stock, not currently available listings.](vacancy-stock-2023/vacancy-not-sale-supply-2023-v1.png)

[Download the original 1200 × 630 PNG](vacancy-stock-2023/vacancy-not-sale-supply-2023-v1.png). Original chart by Find Japan Homes, adapted from Nagano Prefecture reference table 2 under the attribution above; CC BY 4.0. Each full bar represents 100% of estimated vacant dwellings in that geography. Japan and Nagano overlap and must not be added. Rounded estimates do not establish statistical significance.

## Validate the downloaded release offline

With Python 3.9 or later, run `python validate-release.py` from this repository. No packages, account, network access or source workbook are required. `datapackage.json` describes all 15 fields, types, geography keys, units and the exact release CSV digest using the Frictionless Data Package / Table Schema v1 descriptor structure. The checker validates the pinned bytes, 48 unique areas, numeric bounds, source-row mapping, retained rounded residuals and 144 named-denominator ratios. Run `python test-validate-release.py` for corruption cases.

A pass establishes release integrity and internal consistency, not independent agreement with the original government workbook, survey accuracy or present availability. For source-level checking use the separately documented exact-workbook reproduction scripts. The small offline checker is specific to this dataset; it is not a general Frictionless validator or official certification. The CSV is unchanged.

## Cite this dataset

Find Japan Homes (2026). *Vacancy is not sale supply: Japan and prefecture housing stock classifications, 2023* (Version 1.0.1) [Data set]. https://github.com/0xdoppo/findjapanhomes-research

[CITATION.cff](CITATION.cff) provides machine-readable dataset citation metadata. This credits the FJH adaptation, not authorship of the original survey. When reusing data, retain the Nagano Prefecture source and adaptation attribution above. No DOI, government endorsement, independent review or earned citation is claimed. The dataset version refers to the unchanged CSV, separately from metadata/tooling updates.
