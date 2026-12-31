# Does a higher vacancy rate mean more homes you can buy?

A worked buyer-research worksheet, December 10, 2026. By Find Japan Homes, operated by Crosscall Labs. We provide property research, not brokerage. AI assisted drafting and arithmetic checks were used. This is an owned research resource, not an independently reviewed publication.

## Start with a dated, comparable question

**Question:** In the October 1, 2023 Housing and Land Survey, did a higher share of vacant dwellings necessarily correspond to a larger count classified for sale?

Tokyo and Nagano provide a counterexample. They are two selected prefectures, not a ranking of investment opportunities or a representative sample of Japan.

| Survey estimate / derived percentage | Tokyo | Nagano Prefecture |
| --- | ---: | ---: |
| Total dwellings | 8,201,400 | 1,039,600 |
| Vacant dwellings | 896,500 | 208,500 |
| Vacant / total dwellings | 10.93% | 20.06% |
| Vacant dwellings classified for sale | 43,800 | 2,900 |
| For-sale / vacant dwellings | 4.89% | 1.39% |
| For-sale / total dwellings | 0.53% | 0.28% |
| Secondary dwellings | 9,600 | 56,000 |
| Secondary / vacant dwellings | 1.07% | 26.86% |

Nagano's higher vacancy percentage did not imply a larger estimated count classified for sale. The areas have different housing stocks and vacancy compositions. The table does not establish lower prices, greater bargaining power, accessibility to overseas buyers, or a causal effect of second homes.

Secondary dwellings are retained as a separate source category. Do not relabel all vacancies as abandoned homes, or treat all secondary dwellings as permanently unused. The for-sale classification is not a verified advertisement or an offer to a specific buyer.

## Reproduce the arithmetic

Use [the version 1 CSV](vacancy-stock-2023/vacancy-stock-2023-v1.csv), rows with geography codes `13` and `20`. Preserve leading zeroes when reading other prefecture codes.

For every percentage above:

```text
percentage = 100 * numerator / named_denominator
display to two decimal places, rounding half up
```

For example, Nagano for-sale / vacant dwellings is `100 * 2,900 / 208,500 = 1.39%` when displayed to two decimal places. Its for-sale / all dwellings is `100 * 2,900 / 1,039,600 = 0.28%`. These answer different questions. The published counts are rounded survey estimates; the displayed decimals do not add precision or establish statistically significant differences.

Run `python validate-release.py` in the repository root for the pinned release integrity and named-denominator checks. That offline check does not replace comparison with the original government workbook or quantify sampling uncertainty.

## Turn a regional statistic into a property research plan

[Download the blank property evidence template (CSV)](property-evidence-template.csv) for spreadsheet use.

Copy this table for a real property you are researching. Leave unknown fields explicitly unknown; do not infer them from a prefectural vacancy rate.

| Evidence to obtain | Record your finding | Source and date | Still unknown / next check |
| --- | --- | --- | --- |
| Price basis: advertised asking price, recorded transaction, auction or rent | | | |
| Exact sale/rent status and whether the source was checked recently | | | |
| Municipality, land parcel and building identity | | | |
| Building and land areas; whether both are included in the advertised price | | | |
| Municipal bank registration, occupancy or renovation conditions | | | |
| Condition, road access, utilities and relevant hazard information | | | |
| Purchase costs and a separately obtained repair / holding-cost budget | | | |
| Whether your intended use is permitted and financing is actually available | | | |

A source link proves where a claim came from; it does not by itself verify current availability, title, condition or your eligibility. Ask the responsible municipality, listing professional or relevant qualified adviser about unresolved property-specific questions. Do not send private identity, banking or contract documents to this repository.

For historical local transaction comparisons, see the [Find Japan Homes Matsumoto report](https://findjapanhomes.com/market/matsumoto-property-prices). Those recorded-price cohorts remain separate from this housing-stock survey and from asking-price observations.

## Source, scope and reuse

Adapted from Nagano Prefecture's [2023 Housing and Land Survey Results Overview](https://tokei.pref.nagano.lg.jp/statistics/27214.html), reference table 2; [original workbook](https://tokei.pref.nagano.lg.jp/statistics-info/statistics_download?pid=27214&type=excel). The original workbook was retrieved December 10, 2026, SHA-256 `246f9ee0d6ed4dedf4b13a13d197708ab64dd203d8847e0e5500a51017c99ffa`. Exact retrieval evidence is in [source.json](vacancy-stock-2023/source.json).

The underlying 48-row adaptation includes Japan and all 47 prefectures. Japan overlaps its prefectures: never add its row to prefectural rows. All housing types included by the source remain in scope; this is not a detached-akiya-only or foreign-buyer dataset. Rounded categories can leave residuals, preserved rather than forced to zero. No confidence intervals are supplied here, and no significance, trend, current inventory or sales probability is claimed.

Original-source [reuse terms](https://tokei.pref.nagano.lg.jp/terms-service); adaptation and this worksheet: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Retain source and adaptation attribution. No original government artwork is reproduced. Use [CITATION.cff](CITATION.cff) when citing the dataset; no DOI or government endorsement is claimed.
