"""Validation of project data, notebook source, stored execution, and exports.

                                NOT A BACKUP ENGINE 

"""
from pathlib import Path
import json
import pandas as pd
import nbformat


# datasets, metrics and analytics roots # 
root=Path(__file__).resolve().parent
data=pd.read_csv(root/'data/raw/hour.csv')
nb=nbformat.read(root/'notebooks/bike_sharing_regression.ipynb',as_version=4)
summary=json.loads((root/'reports/run_summary.json').read_text(encoding='utf-8'))
metrics=pd.read_csv(root/'reports/model_metrics.csv')
cv_folds=pd.read_csv(root/'reports/time_series_cv_fold_results.csv')
cv_summary=pd.read_csv(root/'reports/time_series_cv_summary.csv')

# in this database there are 17379 rows and 17 columns (no 0 values) #
assert data.shape==(17379,17),f'Unexpected dataset shape: {data.shape}'
assert data.isna().sum().sum()==0,'Raw dataset unexpectedly has nulls'
assert data.duplicated().sum()==0,'Exact duplicates found'
assert data.duplicated(['dteday','hr']).sum()==0,'Duplicate hourly timestamps found'
assert (data['casual']+data['registered']==data['cnt']).all(),'Target arithmetic identity failed'
assert data['hr'].between(0,23).all() and (data['cnt']>=0).all(),'Invalid hour or target'
codes=[c.source for c in nb.cells if c.cell_type=='code']
for i,source in enumerate(codes): compile(source,f'notebook_code_cell_{i}','exec')
all_code='\n'.join(codes)
assert 'X_cv, y_cv = X_train.iloc[::4]' in all_code, 'CV subset sampling not ::4'
assert 'df.iloc[:split_idx].iloc[::4].iloc[train_index]' in all_code, 'Seasonal train-fold index mismatch'
assert 'df.iloc[:split_idx].iloc[::4].iloc[valid_index]' in all_code, 'Seasonal validation-fold index mismatch'
assert 'every fourth chronological observation' in all_code.lower(), 'Sampling comment inconsistent'
assert 'project_version":"4.1' in all_code, 'Summary project version is not 4.0'
assert all(x in all_code for x in ['hour_sin','hour_cos','temp_squared','day_index']), 'Engineered features missing'
assert len(cv_folds[cv_folds.Model=='Weekday-hour seasonal profile'])==3, 'Expected 3 seasonal folds'
stored_errors=[(i,o.ename,o.evalue) for i,c in enumerate(nb.cells) if c.cell_type=='code' for o in c.get('outputs',[]) if o.output_type=='error']
assert not stored_errors, f'Stored notebook errors: {stored_errors}'

# there should be 37 coding cells in total #
codecells=[c for c in nb.cells if c.cell_type=='code']
assert len(codecells)==37 and all(c.execution_count is not None for c in codecells), 'Not all 37 code cells have stored execution counts'
assert summary['project_version']=='4.1'
assert summary['dataset_rows']==len(data)
assert summary['train_rows']+summary['test_rows']==len(data)
assert summary['train_end']<summary['test_start'],'Chronological split overlap'

# figure count should be exactly 29 #
assert summary['figure_count']==29
figures=list((root/'reports/figures').glob('*.png'))
assert len(figures)==29,f'Expected 29 figures, got {len(figures)}'
assert summary['selected_model_by_cv']=='Tuned HistGradientBoosting'
assert summary['selected_model_by_cv'] == 'Tuned HistGradientBoosting'

# results had to be updated in the 4.1 version update #
assert abs(
    summary['selected_cv_mae'] - 51.36215142549605
) < 1e-4
assert abs(summary['final_test_MAE'] - 45.12717813116887) < 1e-4

# display outputs for user to see individual checks being completing #
assert (metrics['Split']=='Test').sum()>=10
assert summary['selected_model_by_cv'] in set(metrics['Model'])
print('PASS: data checks, leakage-sensitive exclusions, CV sampling alignment, syntax, execution counts/errors, chronological split, metrics and 29 figure inventory.')
print(f"Dataset {len(data):,} rows | CV-selected {summary['selected_model_by_cv']} | Holdout MAE {summary['final_test_MAE']:.3f} | figures {len(figures)}")
print('Reminder: validate script is a quick integrity check; clean execution in your own VS Code is still required.')