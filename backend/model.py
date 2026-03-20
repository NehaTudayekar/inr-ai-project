import pandas as pd
from sklearn.svm import SVR
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
df = pd.read_csv("../dataset/INR_dataset.csv")

# Clean column names (VERY IMPORTANT)
df.columns = df.columns.str.strip()

print("Columns:", df.columns)

# Rename columns (to match code easily)
df = df.rename(columns={
    "Previous_INR": "previous_inr",
    "Current_INR": "current_inr",
    "Target_INR_Min": "target_min",
    "Target_INR_Max": "target_max",
    "gender": "gender",
    "age": "age"
})

# Encode gender
df['gender'] = df['gender'].map({'Male': 1, 'Female': 0})

# ⚠️ IMPORTANT: You don't have "previous_dose"
# So we will predict using INR values instead

X = df[['age', 'gender', 'previous_inr', 'current_inr']]

# Use Current_INR as target temporarily
y = df['current_inr']

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = SVR(kernel='linear')
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/svr_model.joblib")

print("✅ Model trained successfully!")