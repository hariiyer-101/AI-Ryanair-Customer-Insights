# ✈️ AI Ryanair Customer Insights Assistant

An AI-powered Retrieval-Augmented Generation (RAG) application that allows users to ask natural language questions about Ryanair customer reviews and receive evidence-based summaries generated using Large Language Models (LLMs).

---

## 📌 Project Overview

This project demonstrates how Retrieval-Augmented Generation (RAG) can be used to analyse thousands of airline customer reviews.

Instead of relying only on an LLM's general knowledge, the application retrieves the most relevant customer reviews using semantic search before generating a final response. This makes the answers more accurate and grounded in real customer feedback.

Example questions include:

- Why do passengers complain about delays?
- What do customers think about baggage fees?
- How is the cabin crew rated?
- What are the most common customer complaints?
- What do passengers like most about Ryanair?

---

## 🚀 Features

- Semantic search using Sentence Transformers
- Vector database using ChromaDB
- Retrieval-Augmented Generation (RAG)
- OpenAI GPT-powered summarisation
- Interactive command-line chatbot
- Conversation memory for follow-up questions
- Persistent vector database (embeddings generated only once)

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| Pandas | Data loading & analysis |
| Sentence Transformers | Generate text embeddings |
| ChromaDB | Vector database |
| OpenAI API | LLM for answer generation |
| python-dotenv | Secure API key management |

---

## 🧠 AI Pipeline

```text
                 Ryanair Reviews Dataset
                          │
                          ▼
                  Load Review Comments
                          │
                          ▼
          Generate Embeddings (MiniLM-L6-v2)
                          │
                          ▼
           Store Embeddings in ChromaDB
                          │
────────────────────────────────────────────

               User asks a question
                          │
                          ▼
          Convert Question to Embedding
                          │
                          ▼
      Retrieve Most Relevant Customer Reviews
                          │
                          ▼
        Build Prompt with Retrieved Context
                          │
                          ▼
              OpenAI GPT-4.1 Mini
                          │
                          ▼
          Generate Evidence-Based Answer
```

---

## 📂 Project Structure

```text
AI-Ryanair-Customer-Insights/
│
├── data/
│   └── ryanair_reviews.csv
│
├── learning/
│   ├── 01_EDA.py
│   ├── 02_NLP.py
│   ├── 03_Bag_of_Words.py
│   ├── 04_TFIDF.py
│   ├── 05_Embeddings.py
│   ├── 06_VectorDB.py
│   └── 07_RAG.py
│
├── data_loader.py
├── ryanair_retrieval.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Key AI Concepts Demonstrated

- Exploratory Data Analysis (EDA)
- Natural Language Processing (NLP)
- Tokenisation
- Stop Word Removal
- Bag of Words
- TF-IDF
- Sentence Embeddings
- Semantic Search
- Vector Databases
- Retrieval-Augmented Generation (RAG)
- Prompt Engineering
- Large Language Models (LLMs)

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/hariiyer-101/AI-Ryanair-Customer-Insights.git
```

Move into the project

```bash
cd AI-Ryanair-Customer-Insights
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
OPENAI_API_KEY=your_api_key_here
```

Run the application

```bash
python ryanair_retrieval.py
```

---

## 💬 Example Interaction

**User**

```
Why do passengers complain about delays?
```

**AI**

```
Passengers mainly complain about:

• Frequent flight delays
• Poor communication regarding delays
• Missed onward travel connections
• Lack of customer support
• Compensation only available after three hours
```

---

## 📚 Dataset

This project uses the **Ryanair Reviews & Ratings** dataset available on Kaggle.

---

## 🔒 Security

Sensitive files are excluded using `.gitignore`.

These include:

- `.env`
- `.venv`
- `chroma_db`
- `.idea`

---

## 🔮 Future Improvements

- Streamlit web application
- Interactive dashboard
- Better prompt engineering
- Multi-document retrieval
- Source citations
- Docker deployment
- Cloud deployment (Azure / AWS)
- REST API using FastAPI

---

## 👨‍💻 Author

**Hariharan Iyer**

Built as part of my transition from Data Analytics into AI Engineering, focusing on Retrieval-Augmented Generation (RAG), Vector Databases, and Large Language Models.