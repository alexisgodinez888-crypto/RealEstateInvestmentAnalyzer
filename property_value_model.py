import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestRegressor
import joblib
import os

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    root_mean_squared_error
)

# ============================
# Load Data
# ============================

df = pd.read_csv("data/train.csv")

# Target and Features

X = df.drop("SalePrice", axis=1)
y = df["SalePrice"]

# ============================
# Identify Column Types
# ============================

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns

categorical_features = X.select_dtypes(
    include=["object", "string"]
).columns

# ============================
# Preprocessing
# ============================

numeric_transformer = Pipeline(
    steps=[
        ("imputer",
         SimpleImputer(strategy="median"))
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer",
         SimpleImputer(strategy="most_frequent")),
        ("onehot",
         OneHotEncoder(handle_unknown="ignore"))
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num",
         numeric_transformer,
         numeric_features),

        ("cat",
         categorical_transformer,
         categorical_features)
    ]
)

# ============================
# Train Test Split
# ============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ============================
# Build Model
# ============================

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),

        ("regressor",
         RandomForestRegressor(
             n_estimators=200,
             random_state=42
         ))
    ]
)
# ============================
# Train
# ============================

print("Training model...")

model.fit(X_train, y_train)

# ============================
# Predict
# ============================

predictions = model.predict(X_test)

# Actual vs Predicted Plot

os.makedirs("outputs", exist_ok=True)

plt.figure(figsize=(8,6))

plt.scatter(
    y_test,
    predictions,
    alpha=0.6
)

plt.xlabel("Actual Sale Price")
plt.ylabel("Predicted Sale Price")
plt.title("Actual vs Predicted Housing Prices")

plt.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    color="red",
    linestyle="--"
)

plt.tight_layout()

plt.savefig("outputs/actual_vs_predicted.png")

plt.show()

# ============================
# Evaluate
# ============================

r2 = r2_score(y_test, predictions)

mae = mean_absolute_error(
    y_test,
    predictions
)

rmse = root_mean_squared_error(
    y_test,
    predictions
)

print("\nRESULTS")
print("-" * 30)

print(f"R² Score: {r2:.3f}")
print(f"MAE: ${mae:,.2f}")
print(f"RMSE: ${rmse:,.2f}") 

# ============================
# Save Model
# ============================

os.makedirs("models", exist_ok=True)

joblib.dump(
    model,
    "models/housing_price_model.pkl"
)

print("\nModel saved successfully!")

# ============================
# Feature Importance
# ============================

rf = model.named_steps["regressor"]

importance_df = pd.DataFrame({
    "Feature": numeric_features,
    "Importance": rf.feature_importances_[:len(numeric_features)]
})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 15 Most Important Features")
print("-" * 30)

print(importance_df.head(15))