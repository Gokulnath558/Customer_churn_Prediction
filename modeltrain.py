import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from database_connection import connection

def train_model_from_db():
    try:
        # Fetch latest data from database
        query = "SELECT * FROM customers"
        df = pd.read_sql(query, connection)
        
        if df.empty:
            print("No data in database to train.")
            return

        # Prepare Data
        # Drop ID if exists
        if 'customerID' in df.columns:
            df = df.drop('customerID', axis=1)
            
        # Ensure TotalCharges is numeric
        df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
        df["TotalCharges"] = df["TotalCharges"].fillna(df["TotalCharges"].median())

        X = df.drop("Churn", axis=1)
        y = df["Churn"]

        # Define preprocessing
        cat_cols = X.select_dtypes(include="object").columns
        
        preprocess = ColumnTransformer([
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols)
        ], remainder="passthrough")

        # Create Pipeline
        model_pipeline = Pipeline([
            ("preprocess", preprocess),
            ("classifier", RandomForestClassifier(random_state=42))
        ])

        # Split and Train
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model_pipeline.fit(X_train, y_train)

        # Save Model
        joblib.dump(model_pipeline, "models/churn_model.pkl")
        print("Model retrained successfully using database records.")
        
    except Exception as e:
        print(f"Error during retraining: {e}")

if __name__ == "__main__":
    train_model_from_db()
