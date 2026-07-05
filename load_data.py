import pandas as pd
df=pd.read_csv("dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv")
print(df.head())
print("\nRows and Columns")
print(df.shape)
print("\nColumn Names")
print(df.columns)
print("\nInformation")
print(df.info())