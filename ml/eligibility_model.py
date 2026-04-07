import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder
import joblib

# Load dataset
data = pd.read_csv("data/synthetic_data.csv")

# Encode categorical features
le_gender = LabelEncoder()
le_blood = LabelEncoder()

data["gender"] = le_gender.fit_transform(data["gender"])
data["blood_type"] = le_blood.fit_transform(data["blood_type"])

# Features and target
X = data[[
    "age",
    "gender",
    "donation_count",
    "days_since_last_donation"
]]
y = data["eligible"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Eligibility Model Accuracy: {accuracy:.2f}")
print(classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "ml/eligibility_model.pkl")
