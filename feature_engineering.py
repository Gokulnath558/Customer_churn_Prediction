import pandas as pd

df = pd.read_csv("dataset/cleaned_telco.csv")

# Fix TotalCharges issue
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df["TotalCharges"].fillna(df["TotalCharges"].median(), inplace=True)

# Drop ID column
df.drop("customerID", axis=1, inplace=True)

# Save clean dataset (NO encoding here)
df.to_csv("dataset/final_telco.csv", index=False)

print("Feature preparation completed")
