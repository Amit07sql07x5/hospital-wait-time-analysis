import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

NUM_RECORDS = 10000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

DEPARTMENTS = ['Emergency', 'Cardiology', 'Orthopedics', 'Pediatrics', 'General Medicine', 'Neurology', 'Oncology', 'Gynecology']
URGENCY_LEVELS = ['Critical', 'High', 'Medium', 'Low']
ADMISSION_TYPES = ['Emergency', 'Elective', 'Walk-in', 'Referral']
DOCTORS = [f"Dr. {name}" for name in [
    'Sharma', 'Mehta', 'Verma', 'Singh', 'Patel', 'Roy', 'Das', 'Kumar',
    'Gupta', 'Joshi', 'Reddy', 'Nair', 'Bose', 'Iyer', 'Chopra'
]]
DIAGNOSES = [
    'Hypertension', 'Diabetes', 'Fracture', 'Appendicitis', 'Pneumonia',
    'Asthma', 'Heart Attack', 'Stroke', 'Fever', 'Anemia',
    'Kidney Stone', 'Back Pain', 'Migraine', 'Infection', 'Cancer Screening'
]
OUTCOMES = ['Discharged', 'Admitted', 'Referred', 'Under Observation']
GENDERS = ['Male', 'Female', 'Other']
INSURANCE = ['Yes', 'No']

WAIT_TIME_RANGES = {
    'Critical': (2, 10), 'High': (10, 30), 'Medium': (30, 90), 'Low': (60, 180)
}
TREATMENT_TIME_RANGES = {
    'Emergency': (30, 180), 'Cardiology': (60, 240), 'Orthopedics': (45, 200),
    'Pediatrics': (20, 120), 'General Medicine': (15, 90), 'Neurology': (60, 300),
    'Oncology': (90, 360), 'Gynecology': (30, 150)
}

hour_probs = np.array([0.01,0.01,0.01,0.01,0.01,0.02,0.04,0.06,0.07,0.07,0.07,0.07,
                        0.06,0.06,0.06,0.06,0.06,0.06,0.05,0.05,0.04,0.03,0.02,0.01])
hour_probs = hour_probs / hour_probs.sum()

records = []
for i in range(NUM_RECORDS):
    dept = random.choice(DEPARTMENTS)
    urgency = np.random.choice(URGENCY_LEVELS, p=[0.1, 0.25, 0.40, 0.25])
    days_offset = random.randint(0, (END_DATE - START_DATE).days)
    hour = int(np.random.choice(range(24), p=hour_probs))
    admission_time = START_DATE + timedelta(days=days_offset, hours=hour, minutes=random.randint(0,59))
    wait_time = random.randint(*WAIT_TIME_RANGES[urgency])
    treatment_time = random.randint(*TREATMENT_TIME_RANGES[dept])
    discharge_time = admission_time + timedelta(minutes=wait_time + treatment_time)
    satisfaction = round(max(1.0, min(5.0, 5 - (wait_time/60) + np.random.normal(0, 0.5))), 1)
    age = int(max(1, min(95, np.random.normal(45, 18))))

    records.append({
        'patient_id': f'P{1000+i}',
        'age': age,
        'gender': random.choice(GENDERS),
        'department': dept,
        'doctor': random.choice(DOCTORS),
        'diagnosis': random.choice(DIAGNOSES),
        'urgency_level': urgency,
        'admission_type': random.choice(ADMISSION_TYPES),
        'has_insurance': random.choice(INSURANCE),
        'admission_datetime': admission_time.strftime('%Y-%m-%d %H:%M:%S'),
        'discharge_datetime': discharge_time.strftime('%Y-%m-%d %H:%M:%S'),
        'wait_time_mins': wait_time,
        'treatment_time_mins': treatment_time,
        'total_time_mins': wait_time + treatment_time,
        'outcome': random.choice(OUTCOMES),
        'satisfaction_score': satisfaction
    })

df = pd.DataFrame(records)
df.to_csv('data/hospital_data.csv', index=False)
print(f"Generated {len(df)} records")
print(f"Avg wait time: {df['wait_time_mins'].mean():.1f} mins")
print(f"Avg satisfaction: {df['satisfaction_score'].mean():.2f}/5")
print(df['department'].value_counts())
