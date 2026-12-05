# CISC7204 Class G Team 03 – Final Project Archive

**The Power-Hungry World: Comparing Global Electricity Consumption Across Sectors**
University of Macau, CISC7204 Data Science and Data Visualization, 2026/2027 Semester 1. Research period 1990–2022.
Team: UN CHI KIT, Kelden Jamtsho, Gan Ruiyan, He Yifei, Sheng Tian, Tang Jing.

> **About this copy.** This repository is Kelden Jamtsho's portfolio copy of the Team 03 project, with the full commit history. The original team repository is [UNCHIKIT/CISC7204-GroupG-SemesterProject-Team03](https://github.com/UNCHIKIT/CISC7204-GroupG-SemesterProject-Team03). My role in the team was data collection, preprocessing, supplementary national sources and validation. Portfolio: https://keldenjamtshomc664183.github.io/data-science-portfolio/
Final archive date: 30 November 2026. Public repository: see `GitHub_URL.txt`.

This archive contains the project's applied datasets, the two Jupyter notebooks, the codebook, the figures and dashboard, the pipeline source code and supporting project records. The final report (`cisc7204-Class_G-Team_03-FinalReport.pdf`) and final presentation (`cisc7204-Class_G-Team_03-FinalPPT.pptx`) are submitted as separate files.

## Final submission (5 December 2026)

| File | Location |
|---|---|
| Final report (PDF, 49 pages) and its Word source | `Final_Submission/cisc7204-Class_G-Team_03-FinalReport.pdf` / `.docx` |
| Final presentation (30 slides) | `Final_Submission/cisc7204-Class_G-Team_03-FinalPPT.pptx` |
| Project archive (the submitted zip) | Not stored in this copy. The files in this repository are the archive contents; the zip itself is in the [original team repository](https://github.com/UNCHIKIT/CISC7204-GroupG-SemesterProject-Team03) |
| Team introductory video (5 November) | `CISC7204-Class_G-Team_03_TeamProjectIntroVideo.mp4` (repository root; also in `Project_Documents/`) |

The folders below are the unzipped contents of the project archive. Earlier drafts, proposal versions and working files remain available in the commit history.

## 1 Contents

| Location | What it contains |
|---|---|
| `Datasets/` | 16 CSV files and the UN area code list (`UN_CL_AREA_codelist.xml`): the applied analysis tables (6,932 country-year rows, 198 region-year rows), the UNdata extract, validation and sensitivity outputs, the sector gap table, the supplementary source register, the France comparison input and the Germany/Indonesia/Pakistan national-source extracts. See `Codebook/DATASET_CATALOG.md` |
| `Notebooks/Project_Results_and_Visual_Storytelling.ipynb` | Main entry point: results, tables and the six core figures; Markdown cells evaluate each visual against Alberto Cairo's principles (truthful, functional, beautiful, insightful) |
| `Notebooks/Supplementary_sources.ipynb` | Supplementary national-source investigation: UNdata sector gap table, France/Germany/Indonesia/Pakistan checks and fills, rejected sources, and the source register with licence notes |
| `Codebook/` | Dataset catalog, field definitions, observed types and missing counts |
| `Figures/` | Eighteen PNG figures and the standalone map slider `output_6_7_slider.html` |
| `web/` | Static HTML/Plotly dashboard: `index.html` and `method.html`, with CSV/PNG downloads |
| `team03/` | Python pipeline scripts (nine stages plus an optional documentation generator) |
| `Source_Code/` | Read-only numerical verifier and a notebook execution helper |
| `References/` | Data pipeline, data sources and distribution, notebook validation, input dependencies, supplementary-source resolution, technical findings, and the supporting questions (generation mix and drivers) with their 30 November verification (`SUPPORTING_QUESTIONS_CHECK.md`) |
| `Project_Documents/` | Final proposal (23 November 2026), meeting minutes 01–04 (28 October, 4, 11 and 18 November), Work Plan 02 (10 November), the IEA permission email thread that led to the source change, and the team introductory/demo video (MP4, 5 November) |
| `GitHub_URL.txt` | Public repository address |
| `requirements.txt` | Notebook dependencies |
| `requirements-pipeline-optional.txt` | Additional packages used by the pipeline scripts |

Folder names `team03`, `Figures` and `web` keep the relative paths the original scripts expect.

## 2 Data sources and key definitions

UNdata Energy Balance is the primary source (unit TJ, converted at 3,600 TJ = 1 TWh). The IEA was dropped after its licensing reply (see `Project_Documents/`). Selected national values are applied under four documented flags: Germany 1990 (AGEB linked estimate), Pakistan 1990–92 industry and 2017–22 transport nil (SBP, Pakistan Railways), and Indonesia transport (ESDM HEESI, nine fills). Read `Codebook/DATASET_CATALOG.md` and `Codebook/CODEBOOK.md` first.

The measure is final electricity consumption (FEC) in TWh, not generation or total energy. Reporting-area totals rose from 8,275.153 to 24,936.331 TWh (+201.34%). The same 179 areas observed in all 33 years grew by 184.62%; this is a balanced comparison, not complete global coverage. Top 10/30 shares (71.590%/88.609%) use the complete 2022 reporting denominator. Sector shares use the sum of the four reported sectors. Missing is not zero.

**Redistribution.** UNSD permits attributed non-profit redistribution and Natural Earth is public domain. AGEB's FAQ permits non-commercial use of data and graphics with source credit. National source PDFs (AGEB, ESDM, SBP, NEPRA, EEHC, Energy Commission Malaysia) are **not** included; the supplementary notebook downloads them from the publishers' official URLs when run. Extracted values are cited with their source. See `References/DATA_SOURCES_AND_DISTRIBUTION.md` and `Datasets/supplementary_source_register.csv`.

## 3 Installation

Python 3.12 or later (the final run used Python 3.14 in Jupyter). From the extracted archive root:

macOS / Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt jupyterlab
```

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt jupyterlab
```

## 4 Test run

**Quick numerical check** (prints PASS for counts, balanced coverage, endpoint totals and growth, concentration and sector shares; writes nothing):

```bash
.venv/bin/python Source_Code/verify_core_results.py
```

```powershell
.\.venv\Scripts\python.exe Source_Code\verify_core_results.py
```

**Notebooks.** Start Jupyter (`.venv/bin/python -m jupyter lab`, or `.\.venv\Scripts\python.exe -m jupyter lab` on Windows), open each notebook from the `Notebooks/` folder and choose **Kernel → Restart Kernel and Run All Cells**.

1. `Project_Results_and_Visual_Storytelling.ipynb` reads the datasets and figures only; it writes nothing.
2. `Supplementary_sources.ipynb` needs an internet connection on first run: it downloads the UN code list (if absent) and the national source PDFs into `Datasets/`. It then rewrites its own outputs: `undata_sector_gap_table_1990_2022.csv`, the five national extract CSVs and `supplementary_source_register.csv`. The register is defined in the notebook's final code cell, so a rerun reproduces the submitted file.

**Clean-environment run, 30 November 2026.** Both notebooks were run with Restart and Run All in a fresh kernel: results notebook 7/7 code cells and supplementary notebook 21/21 code cells, executed in order with no errors. The national extract CSVs reproduced byte for byte; the gap table reproduced exactly except for a tie in row order between two areas at the 99.7–99.8% cumulative-share mark. After the run, remove the downloaded PDFs before redistributing the folder.

**Optional notebook runner.** `Source_Code/execute_notebook.py` executes the results notebook from the command line and writes `Review_Run/Project_Results_and_Visual_Storytelling.executed.ipynb`.

## 5 Full pipeline (optional)

The pipeline scripts rebuild the datasets, figures and dashboard from the source downloads. They are provided for transparency; the submitted datasets are the applied results. Run from the archive root, in order:

1. `python team03/download_undata.py`
2. `python team03/build_energy_dataset.py`
3. `python team03/build_mappings.py`
4. `python team03/build_analysis_tables.py`
5. `python team03/build_supplementary_sources.py`
6. `python team03/sensitivity_analysis.py`
7. `python team03/validate_dataset.py`
8. `python team03/make_figures.py`
9. `python team03/make_dashboard.py`

`build_docs.py` is optional and overwrites the generated technical documents. The scripts overwrite files in `Datasets/`, `Figures/` and `web/`, so run them in a separate copy. Some contextual figure inputs (UN XML, Natural Earth GeoJSON, OWID, World Bank and carbon-intensity caches) are not included and are not all fetched automatically; current downloads may differ from the versions used originally. PNG export needs Plotly with Kaleido. See `References/DATA_PIPELINE.md` and `References/MISSING_INPUTS_AND_DEPENDENCIES.md`.

## 6 Viewing the visuals

Open `web/index.html`, `web/method.html` and `Figures/output_6_7_slider.html` in a web browser (double-click, or `open web/index.html` on macOS, `Start-Process .\web\index.html` on Windows). The PNGs in `Figures/` open directly. The six core figures are explained in the results notebook; the generation-mix and driver figures provide context.

## 7 Submission

Each of the six members submits this same archive as `cisc7204-Class_G-Team_03-FinalProjectArchive.zip` through their own Class G Home UMMoodle, selecting their own named group, by **5 December 2026, 23:00**. Individual storytelling videos are submitted separately.
