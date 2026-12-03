# Missing inputs and notebook dependencies

**Update, 30 November 2026:** the UN code list and the France comparison CSV are now in `Datasets/`, and the supplementary notebook downloads the national PDFs itself. The notebook ran cleanly end to end (see `NOTEBOOK_VALIDATION.md`). The table below is the 24 November dependency audit, kept for reference.

Original notebook: Supplementary/Supplementary_sources.ipynb. One Markdown review note was prepended in staging; original cell N is at position N+1. Original code cells and saved outputs remain intact. It expects the archive root as CWD; this is deliberately set by the execution helper.

| Original cell | File literal | Present among submitted ten CSVs? | Access kind |
|---|---|---|---|
| 4 | UN_CL_AREA_codelist.xml | no | INPUT / potential network download |
| 4 | electricity_consumption_1990_2023.csv | yes | INPUT / potential network download |
| 6 | undata_sector_gap_table_1990_2022.csv | yes | OUTPUT (overwrites/writes) |
| 12 | france_electricity_consumption_4sectors_1990_2022.csv | no | INPUT / potential network download |
| 14 | Germany_AGEB_Evaluation_Tables_1990_2024_EBD24e.pdf | no | INPUT / potential network download |
| 14 | germany_ageb_electricity_1990_2024_original.csv | no | OUTPUT (overwrites/writes) |
| 18 | germany_electricity_1990_4sectors.csv | no | OUTPUT (overwrites/writes) |
| 22 | Indonesia_HEESI_2012.pdf | no | INPUT / potential network download |
| 22 | Indonesia_HEESI_2018_final.pdf | no | INPUT / potential network download |
| 24 | indonesia_transport_electricity_2000_2016_heesi.csv | no | OUTPUT (overwrites/writes) |
| 26 | Egypt_EEHC_Annual_Report_2018-2019.pdf | no | INPUT / potential network download |
| 28 | Malaysia_National_Energy_Balance_2022.pdf | no | INPUT / potential network download |
| 30 | Pakistan_SBP_Handbook_Ch2.3_Energy_Consumption.pdf | no | INPUT / potential network download |
| 30 | pakistan_sbp_electricity_by_group_original.csv | no | OUTPUT (overwrites/writes) |
| 37 | pakistan_electricity_fills_sbp.csv | no | OUTPUT (overwrites/writes) |
| 38 | Pakistan_NEPRA_State_of_Industry_Report_2021.pdf | no | INPUT / potential network download |
| 40 | supplementary_source_register.csv | yes | OUTPUT (overwrites/writes) |

## Missing upstream pipeline inputs

`un_all.xml`, `UN_CL_AREA_codelist.xml`, `ne_50m_admin_0_countries.geojson`, `owid_electricity_demand.csv`, `owid_electricity_prod_source.csv`, `carbon_intensity_electricity.csv`, `worldbank_population.json`, `worldbank_gdp_ppp.json`, and the AGEB PDF. Raw/code-list and context absence is documented; no downloaded replacement was used to alter results.

The France comparison CSV is a required local INPUT, not a download automatically provided by this notebook. The Germany/Indonesia/Pakistan extraction CSVs are notebook OUTPUTS absent from this snapshot, not all missing independent inputs. National PDFs can be downloaded by historical code, but were intentionally not fetched during this audit because their permission/source-version questions remain unresolved.

## Original stages retained unchanged

Nine pipeline stage scripts plus build_docs.py are preserved in team03/. Their __file__-relative root paths remain valid because folder names were preserved. No stage was executed for this archive. The current code, Codebook and review notebook override historical documentation that describes eight figures, exact equality or Dash plans.

## Review notebook dependencies

Project_Results_and_Visual_Storytelling.ipynb reads the applied country-year/region-year CSVs and six PNGs, all packaged. It computes only descriptive checks/restatements; no file write or source download occurs. No raw PDF, missing cache or network input is required for that route.
