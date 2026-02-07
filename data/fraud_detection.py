import pandas as pd
from sklearn.model_selection import train_test_split
import numpy as np


beneficiaries = pd.read_csv('notebooks/Train_Beneficiarydata.csv')
inpatients = pd.read_csv('notebooks/Train_Inpatientdata.csv')
outpatients = pd.read_csv('notebooks/Train_Outpatientdata.csv')
labels = pd.read_csv('notebooks/Train_labels.csv')

print(beneficiaries.head())
print(inpatients.head())
print(outpatients.head())
print(labels.head())


print(beneficiaries.info())
print(beneficiaries.isnull().sum())

print(inpatients.info())
print(outpatients.info())
print(labels.info())
