import pandas as pd
import random

# Number of synthetic donors
NUM_RECORDS = 500

blood_types = ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]

data = []

for _ in range(NUM_RECORDS):
    age = random.randint(18, 60)
    donation_count = random.randint(0, 15)
    days_since_last = random.randint(30, 365)

    # Base eligibility rule
    eligible = 1 if (age >= 18 and days_since_last >= 90) else 0

    # Add 5% noise to simulate real-world uncertainty
    if random.random() < 0.12:
        eligible = 1 - eligible

    data.append({
        "age": age,
        "gender": random.choice(["Male", "Female"]),
        "blood_type": random.choice(blood_types),
        "donation_count": donation_count,
        "days_since_last_donation": days_since_last,
        "eligible": eligible
    })

df = pd.DataFrame(data)
df.to_csv("data/synthetic_data.csv", index=False)

print("synthetic_data.csv created successfully")
