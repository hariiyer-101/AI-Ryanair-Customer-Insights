import pandas as pd
import nltk
from data_loader import load_data
from nltk.tokenize import word_tokenize
df = load_data("D:/PythonProject/AI-Ryanair-Customer-Insights/ryanair_reviews.csv")

#nltk.download('punkt')
#nltk.download("punkt_tab")

sample_review = df["Comment"].iloc[0]

print("Review:")
print(sample_review)

tokens = word_tokenize(sample_review.lower())

print("\ntokens:")
print(tokens)


from nltk.corpus import stopwords

nltk.download("stopwords")

stop_words = set(stopwords.words("english"))

filtered_tokens = [
    word for word in tokens
    if word.lower() not in stop_words
]

print(filtered_tokens)