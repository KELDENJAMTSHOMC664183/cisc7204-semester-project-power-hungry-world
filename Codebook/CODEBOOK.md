# Codebook and analytical definitions

Country-year key: `(code, year)`, unique. Regional key: `(region, year)`, with World stored separately. Main analysis: 1990–2022; cleaned source: 1990–2023.

TWh = numeric TJ / 3600. `B25_FEC` is total final consumption; Industry=`B26_121`; Transport=`B40_122`; Residential=`B50_1231`; Services/Other=`B48_1232+B49_1235+B51_1234`, using at least one available component. Parent `B47_123` is excluded to avoid double counting. Raw HSO metadata remains unverified.

Reporting-area FEC sums available area observations in each year. Balanced panel uses the same 179 codes present in all 33 years; it is not complete global coverage. Country concentration divides by all-reporting 2022 FEC (24,936.331 TWh). Sector shares divide by the sum of the four reported sector totals.

NaN/empty cells are missing, not zeros. Y/N ESTIMATE is source provenance; decision flags are interventions. No UN-estimate exclusion sensitivity was completed. Four-sector sums are within 1% of FEC, but nine Indonesian rows are non-exact, maximum 0.223 TWh.

## Fields by dataset

### analysis_country_year.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| code | int64 | UN statistical reporting-area identifier; retain combined territories; preserve leading zeroes when reading as text | 0 |
| area | str | UN reporting-area label, not necessarily a sovereign state | 0 |
| iso2 | str | Two-letter mapping identifier; missing for some entities | 55 |
| iso3 | str | Three-letter mapping identifier; missing for some entities | 133 |
| admin | str | Mapped administrative polygon name, not proof of identical historical boundary | 100 |
| region | str | Five-continent classification; World appears only in regional output | 0 |
| subregion | str | UN-style geographic subregion | 0 |
| year | int64 | Observation year; applied analysis 1990–2022; Pakistan source fiscal alignment qualified | 0 |
| Industry | float64 | Reported/adjusted industrial final electricity consumption (TWh) | 669 |
| Transport | float64 | Reported transport final electricity (TWh); missing not zero; nil-railway interpretation limited | 4398 |
| Residential | float64 | Reported residential final electricity consumption (TWh) | 231 |
| Services_Other | float64 | Sum of available agriculture/fishing/other service components (TWh), min_count=1 | 157 |
| FEC | float64 | Separate published/adjusted final electricity total (TWh), not necessarily exact four-sector sum | 0 |
| flag_germany_linked | int64 | 1 for Germany linked 1990 estimate, else 0 | 0 |
| flag_fec_recomputed | int64 | 1 for Pakistan industry/FEC correction 1990–1992, else 0 | 0 |
| flag_reported_nil | int64 | 1 for Pakistan transport recorded nil 2017–2022, else 0; railway evidence narrower than all transport | 0 |
| flag_indonesia_heesi | int64 | 1 for nine Indonesian transport fills, else 0 | 0 |



### analysis_region_year.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| region | str | Five-continent classification; World appears only in regional output | 0 |
| year | int64 | Observation year; applied analysis 1990–2022; Pakistan source fiscal alignment qualified | 0 |
| Industry | float64 | Reported/adjusted industrial final electricity consumption (TWh) | 0 |
| Transport | float64 | Reported transport final electricity (TWh); missing not zero; nil-railway interpretation limited | 0 |
| Residential | float64 | Reported residential final electricity consumption (TWh) | 0 |
| Services_Other | float64 | Sum of available agriculture/fishing/other service components (TWh), min_count=1 | 0 |
| FEC | float64 | Separate published/adjusted final electricity total (TWh), not necessarily exact four-sector sum | 0 |



### country_region.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| code | int64 | UN statistical reporting-area identifier; retain combined territories; preserve leading zeroes when reading as text | 0 |
| area | str | UN reporting-area label, not necessarily a sovereign state | 0 |
| iso2 | str | Two-letter mapping identifier; missing for some entities | 2 |
| subregion_code | int64 | UN geographic subregion classification code; mapping metadata | 0 |
| subregion | str | UN-style geographic subregion | 0 |
| region | str | Five-continent classification; World appears only in regional output | 0 |
| iso3 | str | Three-letter mapping identifier; missing for some entities | 5 |
| admin | str | Mapped administrative polygon name, not proof of identical historical boundary | 4 |
| matched | int64 | Stored polygon metadata match indicator, 1 matched / 0 unmatched | 0 |



### electricity_consumption_1990_2023.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| REF_AREA | int64 | Numeric UN reporting-area code in cleaned source | 0 |
| TIME_PERIOD | int64 | UN observation year, 1990–2023 in cleaned extract | 0 |
| TRANSACTION | str | UN energy transaction code; mapping described below | 0 |
| OBS_VALUE | float64 | Source numeric quantity; pipeline interprets as TJ and divides by 3600 | 0 |
| ESTIMATE | str | Original UN estimate status Y/N, distinct from four decision flags | 0 |
| UNIT | str | Original source unit label HSO retained; original XML metadata absent | 0 |



### natural_earth_index.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| UN_A3 | int64 | Natural Earth UN-style three-digit area identifier; may differ from combined UNdata reporting code | 0 |
| ISO_A3 | str | Natural Earth three-letter ISO-style code; sentinel values possible | 0 |
| ISO_A2 | str | Natural Earth two-letter ISO-style code; sentinel values possible | 1 |
| ADMIN | str | Natural Earth administrative feature name | 0 |
| NAME | str | Natural Earth feature display name | 0 |



### sensitivity_analysis.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| scenario | str | Counterfactual decision specification in stored sensitivity output | 0 |
| world_fec_1990 | float64 | 1990 reporting FEC under scenario (TWh), stored rounded output | 0 |
| world_fec_2022 | float64 | 2022 reporting FEC under scenario (TWh), stored rounded output | 0 |
| fixed_sample_countries | int64 | Number of areas in scenario fixed sample selected by availability at the baseline; count | 0 |
| top30_share_2022_pct | float64 | Top 30 FEC / all-reporting 2022 FEC, percent | 0 |
| industry_share_1990_pct | float64 | Industry as percentage of reported four-sector sum in 1990 | 0 |



### supplementary_source_register.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| country | str | Statistical country/source subject label | 0 |
| gap | str | Country/sector/year coverage issue assessed | 0 |
| source | str | Publication or dataset examined | 0 |
| decision | str | Accepted/rejected/unresolved source decision; historic records may be stale | 0 |
| reason / caveat | str | Reason, source boundary or qualification for decision | 0 |
| licence | str | Historic source-register statement, not a verified blanket licence | 0 |
| source_url | str | Publisher or source URL; availability is not permission | 4 |



### undata_sector_gap_table_1990_2022.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| code | int64 | UN statistical reporting-area identifier; retain combined territories; preserve leading zeroes when reading as text | 0 |
| area | str | UN reporting-area label, not necessarily a sovereign state | 0 |
| FEC_2022_TWh | float64 | 2022 final electricity quantity, TWh; gap table may use rounded source values | 0 |
| Industry | str | Textual missing-year summary (complete/ABSENT/missing years), not a numeric sector quantity | 0 |
| Transport | str | Textual missing-year summary (complete/ABSENT/missing years), not a numeric sector quantity | 0 |
| Residential | str | Textual missing-year summary (complete/ABSENT/missing years), not a numeric sector quantity | 0 |
| Services/Other | str | Textual missing-year summary (complete/ABSENT/missing years), not a numeric sector quantity | 0 |
| share_% | float64 | Area share of gap-table reporting denominator in percent | 0 |
| cum_% | float64 | Cumulative share in sorted gap table, percent | 0 |
| any_gap | bool | Boolean: at least one assessed sector has incomplete reporting | 0 |



### validation_crosscheck.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| country | str | Statistical country/source subject label | 0 |
| year | int64 | Observation year; applied analysis 1990–2022; Pakistan source fiscal alignment qualified | 0 |
| un_fec_twh | float64 | UN applied final electricity consumption (TWh), rounded for cross-check output | 0 |
| owid_demand_twh | float64 | OWID electricity demand (TWh), rounded; different accounting boundary from FEC | 0 |
| ratio | float64 | un_fec_twh / owid_demand_twh; stored rounded ratio, not percentage | 0 |
| status | str | ok when original unrounded ratio falls within heuristic 0.85–0.95 band; otherwise flag | 0 |
| reason | str | Original validator explanatory note; a hypothesis or accounting interpretation, not causal proof | 76 |



### validation_jumps.csv

| Field | Type in CSV read | Unit and meaning | Missing rows |
|---|---|---|---:|
| code | int64 | UN statistical reporting-area identifier; retain combined territories; preserve leading zeroes when reading as text | 0 |
| area | str | UN reporting-area label, not necessarily a sovereign state | 0 |
| year | int64 | Observation year; applied analysis 1990–2022; Pakistan source fiscal alignment qualified | 0 |
| prev_year | int64 | Previous observed year within sorted area series; not necessarily adjacent calendar year | 0 |
| prev_fec_twh | float64 | FEC at previous observed year, TWh, rounded to two decimals | 0 |
| fec_twh | float64 | FEC at current observed year, TWh, rounded to two decimals | 0 |
| change_pct | float64 | 100*(current FEC - previous FEC)/previous FEC; rounded percent; listed when absolute change exceeds 50% | 0 |


