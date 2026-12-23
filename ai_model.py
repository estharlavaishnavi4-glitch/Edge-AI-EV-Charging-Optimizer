
import pandas as pd
import joblib
from pathlib import Path
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

BASE_DIR = Path(__file__).resolve().parent

# Sample EV dataset
data = {
    "battery": [10, 15, 20, 25, 30, 40, 45, 50, 60, 65,
                75, 80, 85, 90, 95, 35, 55, 70, 12, 88],

    "demand": [5, 4, 5, 4, 3, 4, 3, 3, 2, 2,
               2, 1, 2, 1, 1, 4, 3, 2, 5, 1],

    "temperature": [25, 28, 30, 32, 29, 27, 30, 31, 28, 29,
                    27, 30, 32, 29, 28, 31, 30, 29, 28, 31],

    "priority": [
        "High", "High", "High", "High", "High",
        "Medium", "Medium", "Medium", "Medium", "Medium",
        "Low", "Low", "Low", "Low", "Low",
        "Medium", "Medium", "Low", "High", "Low"
    ]
}

df = pd.DataFrame(data)

X = df[["battery", "demand", "temperature"]]
y = df["priority"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

# Save trained model
model_path = BASE_DIR / "ev_priority_model.pkl"
joblib.dump(model, model_path)

print("EV CHARGING AI MODEL")
print("----------------------")
print("Model training completed!")
print("Model accuracy:", accuracy * 100, "%")
print("Model saved successfully!")
print("Saved location:", model_path)
