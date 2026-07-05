import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/cleaned_telco.csv")

plt.figure(figsize=(6, 4))
df["Churn"].value_counts().plot(kind="bar")
plt.title("Customer Churn")
plt.xlabel("Churn")
plt.ylabel("Count")
plt.show()

plt.figure(figsize=(6, 4))
df["Contract"].value_counts().plot(kind="bar")
plt.title("Contract Type")
plt.show()

plt.figure(figsize=(6, 4))
df["MonthlyCharges"].hist(bins=20)
plt.title("Monthly Charges")
plt.xlabel("Monthly Charges")
plt.ylabel("Frequency")
plt.show()
