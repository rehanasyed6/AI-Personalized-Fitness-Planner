
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Load dataset
df = pd.read_csv("data/calories.csv")

print("Dataset Loaded Successfully")

# Display columns
print(df.columns)

# Example features and target
X = df[['Age', 'Height', 'Weight']]
y = df['Calories']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

print("Model Trained Successfully")
import joblib

joblib.dump(model, "models/calorie_model.pkl")

print("Model Saved Successfully")