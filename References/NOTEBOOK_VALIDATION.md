# Notebook validation status

## Final clean-environment run, 30 November 2026

Both notebooks were run by Kelden Jamtsho with Kernel → Restart and Run All in a fresh Jupyter kernel (Python 3.14), with internet access for the supplementary downloads.

| Notebook | Status | Scope |
|---|---|---|
| Project_Results_and_Visual_Storytelling.ipynb | PASS | 7/7 code cells executed in order (1–7), zero error outputs |
| Supplementary_sources.ipynb | PASS | 21/21 code cells executed in order (1–21), zero error outputs; UN code list and national PDFs downloaded; Germany, Indonesia and Pakistan extract CSVs reproduced byte for byte; gap table reproduced except one tie in row order |

Before this run the register in the final code cell was updated to the team's 24 November register (twelve rows, including Bangladesh) and the AGEB licence note was corrected, so a rerun now reproduces the submitted register.

## Earlier status, 24 November 2026

24 November 2026. Tests used a separate disposable copy; no original dataset, figure, dashboard or script was overwritten. No full pipeline stage was executed.

| Notebook | Status | Exact scope |
|---|---|---|
| Project_Results_and_Visual_Storytelling.ipynb | PASS | 17 cells; all seven code cells executed, zero error outputs; six existing PNGs displayed; numerical assertions passed; executed outputs preserved |
| Supplementary_sources.ipynb | BLOCKED, not full-run PASS | 40 original cells and 21 historical execution records retained after one added review note; original cell 2 initialisation ran in isolated copy; original cell 4 hit missing UN area codelist under a deliberate offline guard |

The historical attempt was run through nbclient with automatic downloads explicitly disabled; the guard raised a RuntimeError at the unavailable codelist. This establishes an offline/self-contained failure, not a claim that the URL itself is broken or that all later cells were tested. The France comparison CSV and national originals are additional missing dependencies found by source inspection. No fabricated codelist or France dataset was substituted. The guarded test's failure output was kept outside the submitted notebook so its original outputs remain unchanged.

Data, eighteen PNGs, HTML outputs and original Python scripts retained identical SHA-256 values before and after the isolated execution. The read-only helper also exited 0. The complete original 40-cell sequence (including source, outputs and execution metadata) was compared to the staging historical notebook after its single added review note and matched.

The review runtime was Python 3.12.14, pandas 3.0.1, NumPy 2.3.5, Pillow 13.0.0, nbformat 5.11.1, nbclient 0.11.0, ipykernel 7.4.0, jupyter_client 8.10.0 and IPython 9.19.1. Jupyter dependencies were installed into an audit-only directory; scientific packages came from the existing bundled runtime. This is not a fresh full `.venv` installation or full graphics/source reproduction certificate. Installation succeeded but reported unrelated preexisting SHAP dependency warnings; no SHAP functionality is used here. Windows event-loop/cache/kernel informational warnings did not cause review execution failure.

Markdown in the review notebook explicitly covers question, data/denominator, design, Truthful, Functional, Beautiful, Insightful, limitations and connection to Alberto Cairo, with publisher/interview links. Historical notes are distinguished from contemporary applied results. Browser runtime, offline functionality and downloads were not tested merely by executing a notebook that displays saved PNGs.
