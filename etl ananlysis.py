import pandas as pd
import numpy as np
import sqlite3
import os

print("=" * 55)
print("STEP 1: EXTRACTING DATA")
print("=" * 55)
df = pd.read_csv('data/hospital_data.csv')
print(f"Loaded {len(df)} records | {df.shape[1]} columns")

print("\n" + "=" * 55)
print("STEP 2: TRANSFORMING DATA")
print("=" * 55)

df['admission_datetime'] = pd.to_datetime(df['admission_datetime'])
df['discharge_datetime'] = pd.to_datetime(df['discharge_datetime'])

df['admission_hour']    = df['admission_datetime'].dt.hour
df['admission_day']     = df['admission_datetime'].dt.day_name()
df['admission_month']   = df['admission_datetime'].dt.month_name()
df['admission_year']    = df['admission_datetime'].dt.year
df['admission_quarter'] = df['admission_datetime'].dt.quarter.map({1:'Q1',2:'Q2',3:'Q3',4:'Q4'})
df['is_peak_hour']      = df['admission_hour'].apply(lambda h: 'Peak' if 8 <= h <= 18 else 'Off-Peak')

bins   = [0, 12, 17, 35, 60, 95]
labels = ['Child(0-12)', 'Teen(13-17)', 'Adult(18-35)', 'Middle-Aged(36-60)', 'Senior(60+)']
df['age_group'] = pd.cut(df['age'], bins=bins, labels=labels)

df['wait_category'] = pd.cut(df['wait_time_mins'],
    bins=[0, 15, 45, 90, 999],
    labels=['Excellent(<15m)', 'Good(15-45m)', 'Moderate(45-90m)', 'Poor(>90m)'])

print(f"Features added. Final shape: {df.shape}")

print("\n" + "=" * 55)
print("STEP 3: LOADING INTO SQLite")
print("=" * 55)
conn = sqlite3.connect('data/hospital.db')
df_db = df.copy()
df_db['age_group']          = df_db['age_group'].astype(str)
df_db['wait_category']      = df_db['wait_category'].astype(str)
df_db['admission_datetime'] = df_db['admission_datetime'].astype(str)
df_db['discharge_datetime'] = df_db['discharge_datetime'].astype(str)
df_db.to_sql('patients', conn, if_exists='replace', index=False)
print(f"Loaded {len(df_db)} rows into data/hospital.db")

print("\n" + "=" * 55)
print("STEP 4: SQL ANALYSIS")
print("=" * 55)

queries = {
    "Avg Wait Time by Department": """
        SELECT department,
               ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
               ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction,
               COUNT(*) AS total_patients
        FROM patients GROUP BY department ORDER BY avg_wait_mins DESC
    """,
    "Peak Hours (Top 5)": """
        SELECT admission_hour, COUNT(*) AS patient_count,
               ROUND(AVG(wait_time_mins), 1) AS avg_wait
        FROM patients GROUP BY admission_hour
        ORDER BY patient_count DESC LIMIT 5
    """,
    "Urgency Level Summary": """
        SELECT urgency_level, COUNT(*) AS total,
               ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
               ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
        FROM patients GROUP BY urgency_level ORDER BY avg_wait_mins ASC
    """,
    "Doctor Workload (Top 5)": """
        SELECT doctor, COUNT(*) AS patients_seen,
               ROUND(AVG(wait_time_mins), 1) AS avg_wait,
               ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
        FROM patients GROUP BY doctor ORDER BY patients_seen DESC LIMIT 5
    """,
    "Insurance Impact": """
        SELECT has_insurance, COUNT(*) AS total_patients,
               ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
               ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
        FROM patients GROUP BY has_insurance
    """,
    "Outcome Distribution": """
        SELECT outcome, COUNT(*) AS total,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM patients), 1) AS pct
        FROM patients GROUP BY outcome ORDER BY total DESC
    """
}

for title, query in queries.items():
    print(f"\n{title}")
    print("-" * 45)
    print(pd.read_sql(query, conn).to_string(index=False))

conn.close()
df.to_csv('data/hospital_data_cleaned.csv', index=False)
print("\n✅ ETL COMPLETE")
print("  → data/hospital_data.csv")
print("  → data/hospital_data_cleaned.csv")
print("  → data/hospital.db")