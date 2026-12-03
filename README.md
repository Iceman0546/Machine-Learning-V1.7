# CMP6202 — Bike-Sharing Demand Regression (Version 3.0)

Version 3.0 is a critical revision based on two supervisor reviews. It keeps the bundled UCI data, date-based holdout, leakage exclusions, EDA, baseline comparison, figures and report scaffold, while adding explicit data-quality investigation, feature engineering, three-fold chronological CV, bounded tuning of three model families and stronger residual interpretation.

## Dataset and data-quality audit
- Hourly UCI Bike Sharing dataset: **17,379 rows × 17 columns**. Target: `cnt`.
- Train/test split is by date: **13,891 train rows** (2011-01-01 to 2012-08-06) and **3,488 holdout rows** (2012-08-07 to 2012-12-31).
- Excluded `instant` (identifier) and `casual`/`registered` (components that sum to the target).
- Audited 2,180 zero-windspeed records (retained as possible calm conditions; sensitivity test), 22 zero-humidity records (treated as missing and median-imputed inside pipeline), 165 missing hourly timestamps (reported, not fabricated), `temp`/`atemp` correlation 0.9877 (`atemp` dropped), and target skew 1.277.

## Version 3.0 changes
- Added cyclic hour sine/cosine, hour × working-day interaction, temperature squared, and elapsed-day trend feature.
- Expanded CV to **3 chronological folds**. For computational efficiency, CV uses every fourth training observation, preserving chronological spacing; final fits and holdout scoring use all training/holdout rows.
- Tuned Random Forest, Extra Trees, and HistGradientBoosting (2 settings per model; 6 configurations total) on a training-only quarter-sample with the same 3 chronological folds, then refit best configurations on full training data. This is a compact search, not exhaustive.
- Vectorised leave-one-out seasonal baseline; added month-wise residual bias and period-demand analysis.
- Figures are cleared on run, regenerated; current inventory is **23**.
- Notebook includes saved outputs. For submission, restart kernel and use Run All in your own VS Code environment.

## Current verified run snapshot
- CV-selected model: **Tuned HistGradientBoosting** (CV MAE **56.806**). This is marginally below Random Forest (56.812; difference 0.006), so the CV ranking is effectively a near-tie relative to fold variability. Selection follows the predeclared lowest mean CV MAE rule.
- Holdout MAE **51.286** rentals; RMSE **76.558**; R² **0.8794**.
- Untuned Random Forest holdout: MAE **44.319**, RMSE **71.354**, R² **0.8953**. Extra Trees: MAE **45.041**, RMSE **70.344**, R² **0.8982**. These are reported as holdout diagnostics, not used to change the CV-selected model.
- Tuned RF and ET did not beat their untuned settings in the small search. Tuned HGB improved its training CV MAE relative to its untuned version.
- Training mean demand 174.62 vs holdout mean 248.56. Final-model mean residual by month: September +28.91, October +28.87 (underprediction), December −32.93 (overprediction). This demonstrates seasonal/time drift; the trend feature was tested but had negligible permutation importance for the selected tree model and should not be claimed to solve extrapolation.
- Windspeed sensitivity CV MAE: zeros retained 64.16 vs zero→missing 65.03; the small difference supports retaining zero as potentially valid calm wind, not treating it as proven missing.

## Setup (Windows / VS Code)
1. Extract ZIP and open project folder in VS Code.
2. `python -m venv .venv`
3. Activate: ` .\.venv\Scripts\Activate.ps1` (if blocked, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal).
4. `python -m pip install --upgrade pip`; `pip install -r requirements.txt`.
5. Select the `.venv` kernel in the notebook.
6. Restart Kernel → Run All. Data is bundled; no live download or SSL dependency.

## Key files
- `notebooks/bike_sharing_regression.ipynb` — annotated analysis and stored outputs.
- `data/raw/hour.csv` — bundled original hourly data.
- `reports/figures/` — 23 regenerated plots.
- `reports/` — metrics, CV fold scores, tuning results, quality audit, residual diagnostics, run summary and `RUN_RESULTS.md`.
- `reports/Report_Draft.docx` — refreshed report scaffold with current verified snapshot.
- `ASSESSMENT_ALIGNMENT.md` — checklist based on earlier assessment notes; original full marking brief was not in the Version 2.5 project ZIP.
- `validate_project.py` — static/data/results validation.

## Academic integrity
Use this as a learning aid: verify code and outputs on your computer, understand decisions, write your own report discussion and reflection, cite sources, and declare AI assistance according to university rules. A grade is not guaranteed.

## References
See `REFERENCES.md` and `DATA_PROVENANCE.md` for the UCI dataset and methodology sources.
