import pandas as pd

def load_data():
    return pd.read_csv("transactions.csv")

def basic_info(df):
    print("Shape:", df.shape)
    print("\nColumns:\n", df.columns)
    print("\nSample:\n", df.head())

def transaction_analysis(df):
    print("\nTransaction Types:\n", df['type'].value_counts())

    fraud_counts = df['isFraud'].value_counts()
    print("\nFraud Distribution:\n", fraud_counts)
    print("\nFraud Percentage:", (fraud_counts[1] / len(df)) * 100)

def fraud_by_type(df):
    fraud_by_type = df.groupby('type')['isFraud'].sum()
    total_by_type = df['type'].value_counts()
    fraud_ratio = (fraud_by_type / total_by_type).sort_values(ascending=False)

    print("\nFraud Rate by Transaction Type:\n", fraud_ratio)

def amount_analysis(df):
    threshold = df['amount'].quantile(0.95)
    high_value = df[df['amount'] > threshold]
    print("\nHigh-value threshold:", threshold)
    print("Number of high-value transactions:", len(high_value))
    fraud_avg = df[df['isFraud'] == 1]['amount'].mean()
    nonfraud_avg = df[df['isFraud'] == 0]['amount'].mean()
    print("\nAvg Fraud Amount:", fraud_avg)
    print("Avg Non-Fraud Amount:", nonfraud_avg)
    return threshold

def user_behavior(df):
    txn_counts = df['nameOrig'].value_counts()
    suspicious_users = txn_counts[txn_counts > 50]
    print("\nHighly active users:", len(suspicious_users))

def risk_engine(df, threshold):
    def detect_risk(row):
        score = 0
        if row['amount'] > threshold:
            score += 1
        if row['type'] in ['TRANSFER', 'CASH_OUT']:
            score += 1
        if row['oldbalanceOrg'] > 0 and row['newbalanceOrig'] == 0:
            score += 1
        return score
    def risk_label(score):
        return ["Low", "Medium", "High", "Very High"][min(score, 3)]
    df['risk_score'] = df.apply(detect_risk, axis=1)
    df['risk_label'] = df['risk_score'].apply(risk_label)
    print("\nSample Risk Scores:\n", df[['amount', 'type', 'isFraud', 'risk_score', 'risk_label']].head())

def main():
    df = load_data()
    basic_info(df)
    transaction_analysis(df)
    fraud_by_type(df)
    threshold = amount_analysis(df)
    user_behavior(df)
    risk_engine(df, threshold)

if __name__ == "__main__":
    main()