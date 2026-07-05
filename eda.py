import pandas as pd

df = pd.read_csv("dataset/cleaned_telco.csv")

print("Dataset Shape")
print(df.shape)

print("\nChurn Distribution")
print(df["Churn"].value_counts())

print("\nContract Type")
print(df["Contract"].value_counts())

print("\nPayment Method")
print(df["PaymentMethod"].value_counts())

print("\nInternet Service")
print(df["InternetService"].value_counts())

print("\nAverage Monthly Charges")
print(df.groupby("Churn")["MonthlyCharges"].mean())
