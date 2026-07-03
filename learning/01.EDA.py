from data_loader import load_data

df = load_data("D:/PythonProject/AI-Ryanair-Customer-Insights/ryanair_reviews.csv")
print(df["Recommended"].value_counts())

recommendation_counts = df["Recommended"].value_counts()

total_reviews = len(df)

recommended_pct = (
    recommendation_counts["yes"] / total_reviews
) * 100

not_recommended_pct = (
    recommendation_counts["no"] / total_reviews
) * 100

print(f"Recommended: {recommended_pct:.2f}%")
print(f"Not Recommended: {not_recommended_pct:.2f}%")

print(df["Type Of Traveller"].value_counts())

print(
    df.groupby("Type Of Traveller")["Overall Rating"].mean()
)
print(
df.groupby("Recommended")["Overall Rating"].mean()
)

print(df["Seat Type"].value_counts())

print(
    df.groupby("Seat Type")["Overall Rating"].mean()
)
