import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.Client()

collection = client.create_collection(
    name="ryanair_demo",
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

reviews = [
    "The flight was delayed by 4 hours.",
    "The plane arrived late.",
    "The cabin crew were friendly.",
    "The staff were polite and helpful."
]

embeddings = model.encode(reviews)

collection.add(
    documents=reviews,
    embeddings=embeddings.tolist(),
    ids=["1", "2", "3", "4"]
)

print("Document Stored Successfully")

query = "Show me reviews about delays"

query_embedding = model.encode(query)

results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=2
)

print(results["documents"])