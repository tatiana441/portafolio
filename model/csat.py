"""python csat.py [path/to/Customer_Satisfaction_Sample_Data.csv]"""
import sys
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline

url = 'https://raw.githubusercontent.com/tatiana441/customer-satisfaction-analysis/main/Customer_Satisfaction_Sample_Data.csv'
data = pd.read_csv(sys.argv[1] if len(sys.argv)>1 else url)
assert data['Case Number'].is_unique
# Missing ratings are unknown, not satisfied customers.
rated = data.dropna(subset=['2-CSAT'])
y = rated['2-CSAT'].isin(['Dissatisfied','Very dissatisfied'])
# Exclude survey answers, comments, identifiers and downstream service details.
X = rated[['Case Origin','Customer Request','Type Leve 1']]
train = pd.to_datetime(rated['Cloesed Date'],errors='raise') < '2024-09-01'
model = make_pipeline(OneHotEncoder(handle_unknown='ignore'), LogisticRegression(max_iter=500))
model.fit(X[train], y[train])
score = model.predict_proba(X[~train])[:,1]
test = y[~train]
print(len(data),len(rated), y.sum(),train.sum(),len(test),test.sum())
print('Constant score AP',test.mean(),'Logistic AP',average_precision_score(test,score),'ROC AUC',roc_auc_score(test,score))
