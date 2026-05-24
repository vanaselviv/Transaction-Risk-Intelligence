import pandas as pd

def load_data():
    df = pd.read_csv("Transactions.csv")
    return df.sample(2000, random_state=42)

def compute_risk(df):
    threshold = df['amount'].quantile(0.95)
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
    return df, threshold

def row_to_text(row):
    return f"""
    Transaction of {row['amount']} via {row['type']}.
    Sender balance before: {row['oldbalanceOrg']}, after: {row['newbalanceOrig']}.
    Fraud label: {row['isFraud']}.
    Risk score: {row['risk_score']}, Risk level: {row['risk_label']}.
    """

def explain_transaction(row, threshold):
    reasons = []
    if row['amount'] > threshold:
        reasons.append("high transaction amount")
    if row['type'] in ['TRANSFER', 'CASH_OUT']:
        reasons.append(f"risky transaction type ({row['type']})")
    if row['oldbalanceOrg'] > 0 and row['newbalanceOrig'] == 0:
        reasons.append("complete balance depletion")
    if not reasons:
        return "This transaction is low risk with no suspicious patterns detected."
    return "This transaction is risky due to: " + ", ".join(reasons) + "."