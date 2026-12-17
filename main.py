import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score
from xgboost import XGBClassifier, XGBRegressor
import xgboost as xgb
import shap
from statsmodels.tsa.arima.model import ARIMA
from scipy.stats import linregress

# Simulate CHW monthly behavioral data
chw_ids = [f"CHW_{i}" for i in range(1, 200)]
months = 12
data = []

for chw in chw_ids:
    base_load = np.random.poisson(25)
    trend = np.linspace(0, 15, months)
    load = base_load + trend + np.random.normal(0, 5, months)
    pay_delay = np.random.exponential(15, months) + (load * 0.3)
    engagement_score = 8 - (load * 0.1) - (pay_delay * 0.05) + np.random.normal(0, 1, months)
    for i in range(months):
        data.append([chw, i+1, load[i], pay_delay[i], engagement_score[i]])

df = pd.DataFrame(data, columns=['chw_id', 'month', 'visits', 'pay_delay_days', 'engagement'])

# Create label: did they leave?
chw_summary = df.groupby('chw_id').agg(
    avg_visits=('visits', 'mean'),
    avg_pay_delay=('pay_delay_days', 'mean'),
    drop_engagement=('engagement', lambda x: np.min(x) < 3)
).reset_index()

chw_summary['attrition_risk'] = (chw_summary['drop_engagement'] |
                                 (chw_summary['avg_pay_delay'] > 45)).astype(int)

X = chw_summary[['avg_visits', 'avg_pay_delay']]
y = chw_summary['attrition_risk']

model = RandomForestClassifier()
model.fit(X, y)
chw_summary['predicted_risk'] = model.predict_proba(X)[:, 1]

print("CHWs at High Risk of Attrition:")
print(chw_summary[chw_summary['predicted_risk'] > 0.7].head(10))
