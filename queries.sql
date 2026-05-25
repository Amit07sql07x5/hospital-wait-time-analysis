-- ============================================================
-- Hospital Patient Wait Time & Efficiency Analysis
-- SQL Queries for Analysis & Dashboard
-- ============================================================

-- 1. OVERALL KPIs
SELECT
    COUNT(*)                              AS total_patients,
    ROUND(AVG(wait_time_mins), 1)         AS avg_wait_time_mins,
    ROUND(AVG(treatment_time_mins), 1)    AS avg_treatment_time_mins,
    ROUND(AVG(total_time_mins), 1)        AS avg_total_time_mins,
    ROUND(AVG(satisfaction_score), 2)     AS avg_satisfaction_score,
    ROUND(100.0 * SUM(CASE WHEN wait_time_mins <= 30 THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_seen_within_30mins
FROM patients;

-- 2. AVG WAIT TIME BY DEPARTMENT
SELECT department, COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM patients GROUP BY department ORDER BY avg_wait_mins DESC;

-- 3. PATIENT VOLUME BY HOUR
SELECT admission_hour, COUNT(*) AS patient_count,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins
FROM patients GROUP BY admission_hour ORDER BY admission_hour;

-- 4. PEAK vs OFF-PEAK
SELECT is_peak_hour, COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM patients GROUP BY is_peak_hour;

-- 5. URGENCY LEVEL BREAKDOWN
SELECT urgency_level, COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM patients GROUP BY urgency_level
ORDER BY CASE urgency_level
    WHEN 'Critical' THEN 1 WHEN 'High' THEN 2
    WHEN 'Medium' THEN 3 WHEN 'Low' THEN 4 END;

-- 6. MONTHLY TRENDS
SELECT admission_year, admission_month,
    COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins
FROM patients GROUP BY admission_year, admission_month
ORDER BY admission_year, total_patients DESC;

-- 7. DOCTOR WORKLOAD
SELECT doctor, COUNT(*) AS patients_seen,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM patients GROUP BY doctor ORDER BY patients_seen DESC;

-- 8. OUTCOME DISTRIBUTION
SELECT outcome, COUNT(*) AS total,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM patients), 1) AS pct
FROM patients GROUP BY outcome ORDER BY total DESC;

-- 9. AGE GROUP ANALYSIS
SELECT age_group, COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM patients GROUP BY age_group ORDER BY avg_wait_mins DESC;

-- 10. INSURANCE IMPACT
SELECT has_insurance, COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM patients GROUP BY has_insurance;

-- 11. BUSIEST DAYS
SELECT admission_day, COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins
FROM patients GROUP BY admission_day ORDER BY total_patients DESC;

-- 12. WAIT CATEGORY DISTRIBUTION
SELECT wait_category, COUNT(*) AS total_patients,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM patients), 1) AS pct
FROM patients GROUP BY wait_category ORDER BY total_patients DESC;

-- 13. CRITICAL PATIENTS BY DEPT
SELECT department, COUNT(*) AS critical_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins
FROM patients WHERE urgency_level = 'Critical'
GROUP BY department ORDER BY avg_wait_mins DESC;

-- 14. QUARTERLY TREND
SELECT admission_year, admission_quarter,
    COUNT(*) AS total_patients,
    ROUND(AVG(wait_time_mins), 1) AS avg_wait_mins,
    ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction
FROM patients GROUP BY admission_year, admission_quarter
ORDER BY admission_year, admission_quarter;