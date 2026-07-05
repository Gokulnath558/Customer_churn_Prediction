import pandas as pd

file_path = "dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv"
df = pd.read_csv(file_path)

print("Missing Values")
print(df.isnull().sum())
print("\nDuplicate Records")
print(df.duplicated().sum())

df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"].fillna(df["TotalCharges"].median(), inplace=True)
df.drop_duplicates(inplace=True)

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

df.to_csv("dataset/cleaned_telco.csv", index=False)
print("\nCleaned dataset saved successfully.")
