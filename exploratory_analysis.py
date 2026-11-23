import pandas as pd

# Load dataset
df = pd.read_csv("data/train.csv")

print("=" * 50)
print("DATASET OVERVIEW")
print("=" * 50)

print("\nShape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum().sort_values(ascending=False).head(10))

print("\nSale Price Statistics:")
print(df["SalePrice"].describe())

print("\nTop 10 Most Expensive Homes:")
print(
    df[["SalePrice", "OverallQual", "GrLivArea", "Neighborhood"]]
    .sort_values("SalePrice", ascending=False)
    .head(10)
)

print("\nCorrelation with SalePrice:")
corr = df.corr(numeric_only=True)["SalePrice"].sort_values(
    ascending=False
)

print(corr.head(15))