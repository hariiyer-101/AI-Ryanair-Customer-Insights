import pandas as pd

def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    print("Dataset loaded successfully")
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    return df

if __name__ == "__main__":
    df = load_data("D:/PythonProject/AI-Ryanair-Customer-Insights/ryanair_reviews.csv")
    print(df.head())

'''
print(df.info())
print(df.describe())
print(df.isnull().sum())'''
