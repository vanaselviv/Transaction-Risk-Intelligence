from utils import load_data, compute_risk, row_to_text
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

df = load_data()
df, threshold = compute_risk(df)

texts = df.apply(row_to_text, axis=1).tolist()

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db = FAISS.from_texts(texts, embeddings)

query = "What makes a transaction high risk?"
docs = db.similarity_search(query, k=3)

print("\nSemantic Insights:\n")
for doc in docs:
    print(doc.page_content)