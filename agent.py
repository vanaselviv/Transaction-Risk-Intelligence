from utils import load_data, compute_risk, row_to_text, explain_transaction
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

df = load_data()
df, threshold = compute_risk(df)

texts = df.apply(row_to_text, axis=1).tolist()

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db = FAISS.from_texts(texts, embeddings)

def agent(query):
    query = query.lower()
    if any(word in query for word in ["explain", "analyze", "check"]):
        sample = df.sample(1).iloc[0]
        return explain_transaction(sample, threshold)
    elif any(word in query for word in ["pattern", "similar", "example"]):
        docs = db.similarity_search("high risk transaction", k=2)
        return "\n".join([doc.page_content for doc in docs])
    elif "risk" in query:
        return """High-risk transactions involve:
- Large amounts
- Transfer/Cash-out types
- Balance dropping to zero"""
    else:
        return "I can help with transaction risk analysis."

while True:
    user_input = input("\nAsk something (type 'exit' to stop): ")
    if user_input.lower() == "exit":
        break
    print("\nAgent Response:\n", agent(user_input))