from sklearn.feature_extraction.text import TfidfVectorizer

reviews = ["flight was comfortable",
    "flight was terrible",
    "comfortable flight"]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(reviews)

print("vocabulary:")
print(vectorizer.get_feature_names_out())

print("\nTF-IDF Matrix:")
print(X.toarray())