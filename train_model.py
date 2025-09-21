import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os
# Get current script directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load dataset
data_path = os.path.join(BASE_DIR, "data.csv")
data = pd.read_csv(data_path)

# Features and target
X = data[["hours", "attendance"]]
y = data["marks"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
model_path = os.path.join(BASE_DIR, "model.pkl")
joblib.dump(model, model_path)

print("Model trained and saved as model.pkl")
