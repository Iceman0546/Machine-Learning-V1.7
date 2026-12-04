# CMP6202-Coursework

## Project Overview

This repository contains my CMP6202 AI and Machine Learning coursework project, focusing on **bike-sharing demand prediction using regression techniques**.

The project uses the UCI Bike Sharing hourly dataset to investigate the factors associated with bike rental demand and develop machine learning models capable of predicting the number of rentals (`cnt`).

The dataset contains **17,379 rows and 17 columns**, covering hourly bike-sharing records from 2011 to 2012.

The project includes data exploration, data-quality investigation, feature engineering, regression modelling, chronological cross-validation, hyperparameter tuning and residual analysis.

The final notebook is located at:

`notebooks/bike_sharing_regression.ipynb`

## How to Run the Project

1. Download the repository and extract the project folder.
2. Open the extracted project folder in Visual Studio Code (this is where it was made).
3. Open a terminal in the main project directory.
4. Create a Python virtual environment:

   `python -m venv .venv`

5. Activate the virtual environment in Windows PowerShell:

   `.\.venv\Scripts\Activate.ps1`

   If script execution is blocked, try running:

   `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

   If it still doesnt work maybe your PC has blocked unknown files usage.

6. Install the required libraries:

   `python -m pip install --upgrade pip`

   `pip install -r requirements.txt`

7. Open `notebooks/bike_sharing_regression.ipynb` in VS Code.
8. Select the `.venv` Python environment as the notebook kernel.
9. Select **Restart Kernel** to reset the run and then **Run All** to execute the notebook from beginning to end.

The original dataset is included in the repository, it will download alongside notebbook.

## Tools Used During Development

- Visual Studio Code was used for developing, editing and running the Python notebook.
- Python was used for data processing, visualisation and machine learning.
- Jupyter Notebook support in VS Code was used to organise and execute the analysis.
- Git and GitHub were used for project version control.
- The project uses a `requirements.txt` file to specify the Python libraries needed to run the analysis.

## Project Structure

- `notebooks/bike_sharing_regression.ipynb` – Main notebook containing the data analysis, visualisations, model development and evaluation.
- `data/raw/hour.csv` – Original hourly UCI Bike Sharing dataset.
- `reports/figures/` – Generated charts and visualisations.
- `reports/` – Model results, cross-validation scores, tuning results, data-quality audit and residual analysis.
- `reports/RUN_RESULTS.md` – Summary of the latest Version 4.1 execution results.
- `requirements.txt` – Python libraries required to run the project.
- `REFERENCES.md` – References used throughout the project.
- `DATA_PROVENANCE.md` – Information about the dataset and its source.
- `validate_project.py` – Script for checking project files and results.

## Week 1 – Project Setup and Dataset Loading

- Established the bike-sharing demand prediction project.
- Identified the task as a regression problem.
- Loaded the UCI Bike Sharing hourly dataset.
- Identified `cnt` as the target variable.
- Inspected the dataset structure, columns, data types and descriptive statistics.
- Checked the dataset for duplicate records and initial data-quality issues.

## Tools

- Python
- Visual Studio Code
- Jupyter Notebook
- Pandas
- NumPy

## Week 2 – Data Exploration and Visualisation

- Investigated the distribution of hourly bike rental demand.
- Explored average rentals across different hours of the day.
- Compared demand across weekdays and seasons.
- Investigated the relationship between temperature and bike rental demand.
- Examined demand across different weather conditions.
- Created visualisations to identify patterns in the dataset.
- Used correlation analysis to investigate relationships between numerical variables.

## Tools

- Python
- Pandas
- NumPy
- Matplotlib
- scikit-learn

## Week 3 – Data Quality Investigation and Preparation

- Investigated zero-windspeed and zero-humidity observations.
- Examined missing hourly timestamps without creating artificial target values.
- Investigated the strong correlation between `temp` and `atemp`.
- Retained zero-windspeed observations as potentially valid calm conditions and performed a sensitivity comparison.
- Used a preprocessing pipeline to handle missing values and prepare numerical and categorical features.

## Tools

- Python
- Pandas
- NumPy
- scikit-learn
- Matplotlib

## Week 4 – Feature Engineering and Exploratory Analysis

- Created sine and cosine features to represent the cyclical nature of hourly demand.
- Created an interaction feature between hour and working-day status.
- Added a squared temperature feature to investigate a possible nonlinear relationship.
- Created a day-index feature to investigate changes in demand over time.
- Compared hourly demand patterns between working and non-working days.
- Investigated demand patterns across weekdays and months.
- Examined the relationship between weather conditions and hourly demand.
- Generated additional visualisations to support the analysis.

## Tools

- Python
- Pandas
- NumPy
- Matplotlib
- scikit-learn

## Week 5 – Training and Baseline Models

- Created a chronological training and holdout split based on dates.
- Used 13,891 observations for training and 3,488 observations for holdout evaluation.
- Ensured that later observations were kept separate for final model evaluation.
- Developed a dummy mean baseline.
- Created a weekday-hour seasonal profile baseline.
- Trained Linear Regression and Ridge Regression models.
- Trained Poisson Regression.
- Compared Random Forest, Extra Trees and HistGradientBoosting regression models.
- Evaluated model performance using MAE, RMSE and R².

## Tools

- Python
- Pandas
- NumPy
- scikit-learn
- Matplotlib

## Week 6 – Chronological Cross-Validation and Model Comparison

- Introduced `TimeSeriesSplit` to evaluate models using chronological validation.
- Used three expanding chronological cross-validation folds.
- Used every fourth training observation during cross-validation to reduce computational requirements while preserving chronological order.
- Compared the mean MAE and fold variability across the candidate models.
- Investigated differences between cross-validation performance and holdout performance.
- Kept the holdout dataset separate from model selection.
- Compared model performance using additional evaluation charts.

## Tools

- Python
- Pandas
- NumPy
- scikit-learn
- Matplotlib

## Week 7 – Hyperparameter Tuning and Model Selection

- Used `GridSearchCV` to investigate hyperparameter settings for Random Forest.
- Tuned Extra Trees regression.
- Tuned HistGradientBoosting regression.
- Tested four configurations for each model family, giving 12 configurations in total.
- Used three-fold chronological cross-validation during tuning.
- Refit the selected configurations using the full training dataset.
- Selected the final model using the lowest mean training cross-validation MAE.
- Avoided using holdout results to change the selected model.

The final model selected through cross-validation was **Tuned HistGradientBoosting**, with a mean cross-validation MAE of approximately **51.36**.

## Tools

- Python
- Pandas
- NumPy
- scikit-learn
- Matplotlib

## Week 8 – Final Evaluation and Model Interpretation

- Evaluated the selected model on the chronological holdout dataset.
- Examined the distribution of prediction residuals.
- Examined prediction errors over time.
- Considered limitations such as seasonal demand changes, chronological drift and variation between validation folds.

## Tools

- Python
- Pandas
- NumPy
- Matplotlib
- scikit-learn

## Version 4.1 – Final Results

The latest stored Version 4.1 results show that Tuned HistGradientBoosting was selected using the lowest mean chronological cross-validation MAE.

Evaluation metric / Result 
Cross-validation MAE = 51.3622
Holdout MAE = 45.1272
Holdout RMSE = 69.7101
Holdout R² = 0.90005 

The model achieved an R² of approximately 0.90 on the holdout dataset.

Tuned Extra Trees achieved slightly lower holdout errors in this particular evaluation. However, Tuned HistGradientBoosting remained the selected model because the project used the lowest mean training cross-validation MAE as its predefined selection rule. The holdout results were used for final evaluation rather than model selection.

These results are based on the stored Version 4.1 execution outputs. Running the notebook again may produce small differences depending on the software environment.

## References

UCI Machine Learning Repository – Bike Sharing Dataset.


