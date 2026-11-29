# CMP6202 Regression Project — Bike Sharing Demand

This project predicts hourly bike-rental counts using supervised regression, based on the UCI Bike Sharing dataset. The notebook is written for VS Code/Jupyter and uses an explanatory, cell-by-cell workflow.

## Dataset and academic licence
- **Original source:** UCI Machine Learning Repository, Bike Sharing (dataset 275)
- **Dataset citation:** Fanaee-T, H. (2013). *Bike Sharing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894
- **Licence:** CC BY 4.0 (attribution required). See https://creativecommons.org/licenses/by/4.0/
- **Rows:** Hourly file, approximately 17,379 observations.
- **Target:** `cnt`, total rentals in an hour.
- **Leakage prevention:** `casual` and `registered` are excluded because they add up to the target; `instant` is excluded as a record identifier.
- **Original dataset landing page:** https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

The raw dataset is not bundled because it could not be downloaded in this build environment. The notebook downloads it at runtime from UCI (with a public CSV mirror fallback). If automatic download fails, download the UCI archive manually and put its `hour.csv` file in `data/raw/hour.csv`.

## Open in VS Code
1. Extract this ZIP.
2. Install VS Code, the Python extension and the Jupyter extension.
3. Open the extracted project folder in VS Code.
4. Create/select a Python environment (Python 3.10 or 3.11 recommended).
5. In the VS Code terminal run:
   ```bash
   python -m venv .venv
   ```
   Windows PowerShell:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```
6. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```
7. Open `notebooks/bike_sharing_regression.ipynb`, select the environment kernel, and use **Run All**.

The notebook attempts to download the dataset into `data/raw/`. It generates figures in `reports/figures/` and CSV/JSON metric outputs in `reports/`.

## Project contents
- `notebooks/bike_sharing_regression.ipynb` — annotated, end-to-end regression analysis
- `reports/Report_Draft.docx` — assessment-aligned report draft
- `requirements.txt` — limited dependencies
- `DATA_PROVENANCE.md` — source, licence, attribution and data caveats
- `reports/figures/` — generated visualisations (empty until notebook runs)
- `reports/model_metrics.csv` and `reports/run_summary.json` — generated evaluation outputs (created by notebook run)

## Method
- EDA with 10 meaningful initial plots, then model diagnostics and comparison plots
- Chronological 80/20 holdout split (later period test)
- Pipelines for imputation and one-hot encoding
- Mean dummy baseline, linear regression, Ridge, Random Forest, HistGradientBoosting
- TimeSeriesSplit cross-validation and compact Random Forest grid search
- MAE, RMSE and R²; predicted-versus-actual and residual diagnostics
- Permutation feature importance

## Academic integrity / completion
This is a project scaffold and draft written to support your learning, not a claim that the analysis has been executed in your environment. Run every notebook cell, verify outputs and interpretations, fill report placeholders with your actual results, write an authentic personal reflection, state your AI use accurately, add evidence for certifications you completed, and add your public GitHub repository URL before submission. Do not submit unverified results or placeholder text.
