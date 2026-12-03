# Data sources and distribution audit

Checked 24 November 2026; status updated 30 November 2026. **No blanket public redistribution licence is asserted.** This is an evidence audit, not a legal determination. No restricted IEA original, unauthorised national original PDF or private email is included. Derived numeric outputs and preserved notebook excerpts still require source-aware review; omitting PDFs does not automatically clear derivatives.

## Primary source policies actually inspected

| Source | Evidence | Implication for this candidate |
|---|---|---|
| UNSD Energy Statistics / UNdata | [Official energy data page](https://unstats.un.org/unsd/energystats/data/) permits redistribution with UNSD attribution for non-profit use | Cleaned UN extract retained with attribution; no claim of unlimited commercial rights |
| AGEB | [Official FAQ](https://ag-energiebilanzen.de/faq/sonstiges/) allows noncommercial use of data/graphics with source credit | Stronger current evidence than historical “no licence stated”; Germany estimate remains qualified; original PDF still excluded |
| Natural Earth | [Terms](https://www.naturalearthdata.com/about/terms-of-use/) place raster/vector map data in public domain | Existing boundary index/maps retained; full original GeoJSON absent |
| SBP | [Current disclaimer](https://www.sbp.org.pk/disclaimer.asp) was inspected; previous personal/noncommercial condition is recorded in the notebook/source register, but that exact permission was not re-established on the current page | No original PDF; derivative inclusion is review-only, no general public licence certified |
| ESDM HEESI | [Official publication index](https://www.esdm.go.id/en/publikasi/handbook-of-energy-economic-statistics-of-indonesia); historical record says copyright/no reuse terms; no affirmative reusable licence established in this check | No original PDF; applied fills and historical extracts remain unresolved for final release |
| OWID | [Official FAQ](https://ourworldindata.org/faqs) distinguishes OWID-produced work from third-party data | Must check indicator/provider terms; “OWID” alone does not clear all contextual data |
| World Bank | [Summary terms](https://data.worldbank.org/summary-terms-of-use) generally use CC BY 4.0 with indicator/third-party exceptions | Missing upstream indicator metadata prevents a blanket rights statement for contextual derivatives |

National publications are cited through the original source register and notebook. This audit does not infer permission from a download URL, a public repository or educational intent alone. Source URLs and attribution do not substitute for missing reuse permission.

## Packaged dataset decisions

| File(s) | Origin and use | Distribution status |
|---|---|---|
| electricity_consumption_1990_2023.csv | Cleaned UNdata electricity/sector observations; numeric source values and estimate/unit fields | Attributed non-profit redistribution supported by UNSD terms |
| country_region.csv | UN geography plus Natural Earth mapping metadata | UNSD attribution/non-profit scope and public-domain geometry context |
| natural_earth_index.csv | Natural Earth identifiers and names | Public-domain source policy supported |
| analysis_country_year.csv | UNdata plus flagged Germany/Pakistan/Indonesia values | Mixed-source derived dataset; SBP/ESDM rights not conclusively cleared |
| analysis_region_year.csv | Aggregation of applied data | Inherits the mixed-source qualification |
| sensitivity_analysis.csv | Derived counterfactual scenarios from applied inputs | Inherits applied-data provenance; no raw IEA |
| undata_sector_gap_table_1990_2022.csv | Summaries from cleaned UNdata | UNSD attribution/non-profit scope; derived coverage description |
| supplementary_source_register.csv | Project-authored provenance/source decisions | Retained as documentary evidence; its licence column is not a certificate |
| validation_crosscheck.csv | UN FEC and OWID demand comparison values | Mixed-source output; exact OWID provider permissions remain unverified |
| validation_jumps.csv | Derived changes from applied country-year data | Inherits mixed-source provenance |

## Visuals, notebook outputs and embedded data

Core consumption PNGs/slider inherit the applied dataset qualification. Contextual PNGs 8 and 10–18 use generation/population/GDP/carbon inputs whose original caches and exact licence metadata are absent. The HTML also embeds eighteen CSV downloads, not merely pictures: treating it as “just a dashboard” would overlook those data. `EMBEDDED_DATA_INVENTORY.csv` lists payload names, rows, fields and hashes without creating redundant extracted CSV files. Project-authored JavaScript/Python is not relicensed here; bundled Plotly notices are retained unchanged.

The historical notebook preserves source-table excerpts and extracted numeric outputs. Their retention in this internal candidate is not evidence of permission to republish every excerpt. No missing source is reconstructed from those outputs and mislabelled an original dataset.

## Complete-data requirement (status 30 November 2026)

All applied CSVs, both notebooks, the figures and the dashboard are supplied, together with the UN area code list, the French comparison CSV and the national extract CSVs. National source PDFs are not redistributed; the supplementary notebook downloads them from the publishers' official URLs, and it ran end to end on 30 November 2026. Original raw UN XML, the Natural Earth GeoJSON and some contextual upstream caches used by the figure pipeline are not included; their absence is documented in `MISSING_INPUTS_AND_DEPENDENCIES.md`.
