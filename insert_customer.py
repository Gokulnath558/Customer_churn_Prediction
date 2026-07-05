import pandas as pd
import mysql.connector

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="opgokul558",
        database="customer_churn"
    )

    cursor = connection.cursor()

    df = pd.read_csv("dataset/cleaned_telco.csv")

    sql = """
    INSERT INTO customers(
        customerID,
        gender,
        SeniorCitizen,
        Partner,
        Dependents,
        tenure,
        PhoneService,
        MultipleLines,
        InternetService,
        OnlineSecurity,
        OnlineBackup,
        DeviceProtection,
        TechSupport,
        StreamingTV,
        StreamingMovies,
        Contract,
        PaperlessBilling,
        PaymentMethod,
        MonthlyCharges,
        TotalCharges,
        Churn
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    count = 0

    for row in df.itertuples(index=False, name=None):
        try:
            cursor.execute(sql, row)
            count += 1
        except mysql.connector.Error as e:
            print("Skipped:", e)

    connection.commit()

    print(count, "records inserted successfully.")

except mysql.connector.Error as e:
    print("Database Error:", e)

finally:
    if 'cursor' in locals():
        cursor.close()

    if 'connection' in locals() and connection.is_connected():
        connection.close()
