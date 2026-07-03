from sklearn.feature_extraction.text import CountVectorizer

reviews = [
    "flight was comfortable",
    "flight was terrible",
    "comfortable flight"
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(reviews)

print("Vocabulary:")
print(vectorizer.get_feature_names_out())

print("\nMatrix:")
print(X.toarray())