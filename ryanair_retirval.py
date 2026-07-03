import os

import chromadb
from dotenv import load_dotenv
from openai import OpenAI
from sentence_transformers import SentenceTransformer

from data_loader import load_data


# 1. Load API key
load_dotenv()

client_openai = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


# 2. Load dataset
df = load_data("data/ryanair_reviews.csv")

reviews = df["Comment"].dropna().tolist()

print("Number of reviews:", len(reviews))


# 3. Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# 4. Create persistent ChromaDB client
client = chromadb.PersistentClient(
    path="chroma_db"
)


# 5. Create or get collection
collection = client.get_or_create_collection(
    name="ryanair_reviews"
)


# 6. Add reviews only if collection is empty
if collection.count() == 0:
    print("Creating embeddings and storing reviews...")

    embeddings = model.encode(reviews)

    ids = [str(i) for i in range(len(reviews))]

    collection.add(
        documents=reviews,
        embeddings=embeddings.tolist(),
        ids=ids
    )

    print("Reviews stored successfully!")

else:
    print("ChromaDB already contains reviews.")
    print("Total stored reviews:", collection.count())


# 7. Chat memory
chat_history = []


# 8. Start chat loop
while True:
    question = input("\nAsk a question about Ryanair reviews, or type 'exit' to quit: ")

    if question.lower() in ["exit", "quit", "q"]:
        print("Goodbye!")
        break

    query_embedding = model.encode(question)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=8
    )

    retrieved_reviews = results["documents"][0]

    context = "\n\n".join(retrieved_reviews)

    history_text = ""

    for message in chat_history:
        history_text += f"{message['role']}: {message['content']}\n\n"

    prompt = f"""
You are an airline customer insights analyst.

Conversation so far:
{history_text}

Current user question:
{question}

Relevant Ryanair customer reviews:
{context}

Based only on the reviews above and the conversation so far, answer the current user question.
If the user asks a follow-up question like "what about that?", use the conversation history to understand what they mean.
Summarise the key complaint themes clearly.
Do not make up information that is not present in the reviews.
"""

    response = client_openai.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    answer = response.output_text

    print("\nAI Summary:\n")
    print(answer)

    chat_history.append({"role": "user", "content": question})
    chat_history.append({"role": "assistant", "content": answer})

    chat_history = chat_history[-6:]