from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

sentences = [
    "The flight was delayed.",
    "The plane arrived late.",
    "The cabin crew were friendly.",
    "The staff were polite and helpful."
]

embeddings = model.encode(sentences)

print("Embedding Shape:")
print(embeddings.shape)

print("\nFirst 10 values of Review A:")
print(embeddings[0][:10])

similarity_matrix = cosine_similarity(embeddings)

print("Similarity Matrix:",similarity_matrix)