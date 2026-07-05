import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

df = pd.read_csv("dataset/final_telco.csv")

X = df.drop("Churn", axis=1)

y = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = joblib.load("models/churn_model.pkl")

prediction = model.predict(X_test)

print("Accuracy")

print(accuracy_score(y_test, prediction))

print("\nConfusion Matrix")

print(confusion_matrix(y_test, prediction))

print("\nClassification Report")

print(classification_report(y_test, prediction))
