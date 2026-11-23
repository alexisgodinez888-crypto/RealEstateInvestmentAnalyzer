import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    root_mean_squared_error
)

# ============================
# Load Dataset
# ============================

df = pd.read_csv("data/train.csv")

# ============================
# Features for App
# ============================

important_features = [
    "Neighborhood",
    "OverallQual",
    "OverallCond",
    "GrLivArea",
    "LotArea",
    "YearBuilt",
    "GarageCars",
    "GarageArea",
    "TotalBsmtSF",
    "FullBath"
]

X = df[important_features]
y = df["SalePrice"]

# ============================
# Split Features
# ============================

numeric_features = [
    "OverallQual",
    "OverallCond",
    "GrLivArea",
    "LotArea",
    "YearBuilt",
    "GarageCars",
    "GarageArea",
    "TotalBsmtSF",
    "FullBath"
]

categorical_features = [
    "Neighborhood"
]

# ============================
# Preprocessing
# ============================

numeric_transformer = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(strategy="median")
        )
    ]
)

categorical_transformer = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(strategy="most_frequent")
        ),
        (
            "onehot",
            OneHotEncoder(
                handle_unknown="ignore"
            )
        )
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        (
            "num",
            numeric_transformer,
            numeric_features
        ),
        (
            "cat",
            categorical_transformer,
            categorical_features
        )
    ]
)

# ============================
# Train/Test Split
# ============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ============================
# Model
# ============================

model = Pipeline(
    steps=[
        (
            "preprocessor",
            preprocessor
        ),
        (
            "regressor",
            RandomForestRegressor(
                n_estimators=300,
                random_state=42
            )
        )
    ]
)

# ============================
# Train
# ============================

print("Training app model...")

model.fit(
    X_train,
    y_train
)

# ============================
# Predict
# ============================

predictions = model.predict(
    X_test
)

# ============================
# Metrics
# ============================

r2 = r2_score(
    y_test,
    predictions
)

mae = mean_absolute_error(
    y_test,
    predictions
)

rmse = root_mean_squared_error(
    y_test,
    predictions
)

print("\nAPP MODEL RESULTS")
print("-" * 40)

print(f"R² Score: {r2:.3f}")
print(f"MAE: ${mae:,.2f}")
print(f"RMSE: ${rmse:,.2f}")

# ============================
# Save Model
# ============================

joblib.dump(
    model,
    "models/investment_analyzer_model.pkl"
)

print(
    "\nModel saved as "
    "investment_analyzer_model.pkl"
)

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

print("\nTop Features")
print("-" * 40)

print(importance_df)
