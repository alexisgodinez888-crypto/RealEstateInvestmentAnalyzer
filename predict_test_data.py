import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/housing_price_model.pkl")

# Load unseen test data
test_df = pd.read_csv("data/test.csv")

print("Test Shape:")
print(test_df.shape)

# Generate predictions
predictions = model.predict(test_df)

# Create submission file
submission = pd.DataFrame({
    "Id": test_df["Id"],
    "PredictedSalePrice": predictions
})

print("\nFirst 10 Predictions:")
print(submission.head(10))

# Save predictions
submission.to_csv(
    "outputs/predictions.csv",
    index=False
)

print("\nPredictions saved!")
