# CMP6202 — Bike-Sharing Demand Regression (Version 4.1)


## Updated 4.1 Version results
- CV-selected model: **Tuned HistGradientBoosting**
- Training-only 3-fold chronological CV MAE: **51.362**
- Holdout MAE: **45.127 rentals/hour**
- Holdout RMSE: **69.710**
- Holdout R²: **0.9000**


## Data / Dataset
UCI Bike Sharing hourly dataset: 17,379 rows × 17 columns. `cnt` is the target. The chronological split is 13,891 training observations (2011-01-01 to 2012-08-06) and 3,488 holdout observations (2012-08-07 to 2012-12-31).

Data-quality audit:
- 2,180 zero-windspeed observations: retained as potentially valid calm-weather readings; sensitivity experiment compares zero-retained with zero-to-missing.
- 22 zero-humidity values: treated as missing and imputed inside preprocessing.
- 165 missing hourly timestamps: reported, not assigned invented target values.
- `temp`/`atemp` correlation 0.9877: `atemp` excluded to reduce redundancy.
- target skewness 1.2774.

## Engineered features
The notebook's Section 4.1 creates five predictor-only features:
- `hour_sin` and `hour_cos`: cyclic encoding of hour, preserving the relationship between late night and midnight.
- `hour_workingday_interaction`: allows hourly patterns to differ between working and non-working days.
- `temp_squared`: allows a nonlinear temperature relationship.
- `day_index`: elapsed days from the first timestamp, included as a trend candidate and evaluated critically.

These features are derived from timestamp, calendar and weather predictors; they do not use the target variable.


## Version 4.1 improvements
- Corrected seasonal-baseline CV indexing: its fold frame now samples `::4`, exactly matching the feature/target CV subset.
- The CV sampling comment and documentation now consistently state every fourth row.
- Expanded bounded tuning to four configurations per family (12 total): Random Forest, Extra Trees and HistGradientBoosting; each uses 3 chronological folds.
- Notebook now includes research questions, task framing, explicit methodology, brief-to-medium explanations before code/plots, interpretation of EDA, descriptions and trade-offs of model families, comparison using CV and holdout MAE/RMSE/R², selection-rule rationale, diagnostics and limitations.
- Added holdout RMSE and R² comparison plots; total current figures **29**.
- Notebook clean-executed: 37 code cells, no stored errors, including refreshed CSV/figures and run summary.

## Key comparison
| Model | CV MAE | Holdout MAE | Holdout RMSE | Holdout R² |
|---|---:|---:|---:|---:|
| Tuned HistGradientBoosting | **51.362** | 45.127 | 69.710 | 0.9000 |
| Tuned Random Forest | 56.779 | 44.431 | 71.282 | 0.8955 |
| Random Forest | 56.812 | 44.319 | 71.354 | 0.8953 |
| Tuned Extra Trees | 62.778 | 44.169 | 69.312 | 0.9012 |
| Extra Trees | 63.993 | 45.041 | 70.344 | 0.8982 |
| HistGradientBoosting | 60.503 | 55.386 | 81.365 | 0.8638 |
| Ridge | 99.849 | 99.044 | 133.983 | 0.6308 |
| Linear Regression | 103.830 | 98.986 | 133.940 | 0.6310 |
| Dummy mean | 138.081 | 174.971 | 232.559 | -0.1124 |
| Weekday-hour seasonal profile | 90.791 | 100.501 | 143.696 | 0.5753 |
| Poisson Regression | 146.237 | 77.394 | 111.540 | 0.7441 |

Interpretation: CV MAE selects Tuned HistGradientBoosting. Holdout rankings differ, which is expected when validation windows are variable and must not be used retrospectively to select the model. Fold scores show temporal variability; results should be discussed critically.

## SETUP (Windows / VS Code)
1. Extract the ZIP and open the project folder in VS Code.
2. Create an environment: `python -m venv .venv`
3. Activate it: `.\.venv\Scripts\Activate.ps1` (if policy blocks, use `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in the terminal).
4. `python -m pip install --upgrade pip`
5. `pip install -r requirements.txt`
6. Select the `.venv` kernel for the notebook.
7. **Restart Kernel → Run All**. The dataset is bundled, so no online download is required.


