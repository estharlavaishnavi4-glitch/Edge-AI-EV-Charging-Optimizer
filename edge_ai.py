
import joblib
import pandas as pd
from pathlib import Path

# Load trained AI model
BASE_DIR = Path(__file__).resolve().parent
model_path = BASE_DIR / "ev_priority_model.pkl"

model = joblib.load(model_path)

print("===================================")
print("       EDGE AI EV SYSTEM")
print("===================================")

# EV information
ev_data = [
    {"name": "EV1", "battery": 15, "demand": 5, "temperature": 28},
    {"name": "EV2", "battery": 45, "demand": 3, "temperature": 30},
    {"name": "EV3", "battery": 85, "demand": 1, "temperature": 31}
]

# Predict priority locally
for ev in ev_data:

    input_data = pd.DataFrame(
        [[ev["battery"], ev["demand"], ev["temperature"]]],
        columns=["battery", "demand", "temperature"]
    )

    prediction = model.predict(input_data)[0]

    print("\nVehicle:", ev["name"])
    print("Battery:", ev["battery"], "%")
    print("AI Priority:", prediction)

print("\n===================================")
print("EDGE AI PREDICTION COMPLETED")
print("Predictions processed locally!")
print("===================================")
