# 💳 Transaction Risk Intelligence

## 📌 Overview
This project is an end-to-end financial risk analysis system that combines:
- Rule-based risk scoring
- Semantic search using FAISS
- Agent-based query handling

It simulates how financial institutions analyze transaction risk and provide explainable insights.

---

## 📊 Dataset
Dataset is too large to upload.

You can download it from:
https://www.kaggle.com/datasets/ealaxi/paysim1

---

## 🚀 Features

### 🔹 1. Risk Scoring Engine
This component implements a rule-based risk scoring framework that evaluates transaction behavior and assigns risk levels based on domain-driven heuristics.
- Classifies transactions into: Low, Medium, High, Very High
- Based on:
  - Transaction amount
  - Transaction type (TRANSFER, CASH_OUT)
  - Sudden balance drop

---

### 🔹 2. Exploratory Data Analysis (EDA)
This module performs structured exploratory analysis to identify fraud patterns, transaction trends, and key behavioral signals within the dataset.
- Fraud distribution analysis
- Transaction type insights
- High-value transaction detection
- User behavior analysis

---

### 🔹 3. Semantic Search (RAG)
This layer leverages embedding-based semantic search to identify and retrieve transactions with similar risk characteristics.
- Converts transaction data into text format
- Uses FAISS + sentence-transformer embeddings
- Retrieves similar high-risk transaction patterns

---

### 🔹 4. Agent-Based Query System
This component acts as an intelligent decision layer that interprets user queries and dynamically routes them to the appropriate analytical function.
- Accepts user queries
- Dynamically decides action:
  - Explain transaction
  - Show risk patterns
  - Summarize risk logic

---

### 🔹 5. Explainable AI
This layer focuses on interpretability by providing transparent, rule-based explanations for each risk classification.
- Provides clear reasons for why a transaction is risky
- Rule-based and interpretable (important for banking systems)

---

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- FAISS (Vector Search)
- Sentence Transformers (Embeddings)
- LangChain (Vector Store Integration)

---

## 📂 Project Structure

```
transaction-risk-intelligence/
├── eda.py
├── rag_pipeline.py
├── agent.py
├── utils.py
├── transactions.csv
└── README.md
```