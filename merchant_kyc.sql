# DATA ANALYST QUERIES

# 1. Count of Merchants by KYC Status
SELECT kyc_status, COUNT(*) AS merchant_count
FROM merchant_compliance
GROUP BY kyc_status;

# 2. Compliance Score Distribution
SELECT compliance_score, COUNT(*) AS frequency
FROM merchant_compliance
GROUP BY compliance_score
ORDER BY compliance_score;

# 3. Risk Level Breakdown
SELECT risk_level, COUNT(*) AS merchant_count
FROM merchant_compliance
GROUP BY risk_level
ORDER BY merchant_count DESC;

# 4. Address Proof Validity Check
SELECT address_proof_valid, COUNT(*) AS count
FROM merchant_compliance
GROUP BY address_proof_valid;

# 5. Onboarding Date Range
SELECT MIN(onboarding_date) AS earliest_onboarding,
       MAX(onboarding_date) AS latest_onboarding
FROM merchant_compliance;

# 6. Monthly Onboarding Trend
SELECT DATE_FORMAT(onboarding_date, '%Y-%m') AS month,
       COUNT(*) AS merchants_onboarded
FROM merchant_compliance
GROUP BY month
ORDER BY month;

# 7. Null or Missing Values Check
SELECT *
FROM merchant_compliance
WHERE merchant_id IS NULL OR pan_number IS NULL OR gst_number IS NULL
   OR address_proof_type IS NULL OR kyc_status IS NULL
   OR compliance_score IS NULL OR risk_level IS NULL
   OR onboarding_date IS NULL OR review_status IS NULL;

# BUSINESS ANALYST QUERIES

# 8. Overall Compliance Score Statistics
SELECT AVG(compliance_score) AS avg_score,
       MIN(compliance_score) AS min_score,
       MAX(compliance_score) AS max_score
FROM merchant_compliance;

# 9. Compliance Score by Risk Level
SELECT risk_level,
       AVG(compliance_score) AS avg_score,
       COUNT(*) AS merchant_count
FROM merchant_compliance
GROUP BY risk_level
ORDER BY avg_score DESC;

# 10. KYC Status by Risk Level
SELECT risk_level, kyc_status, COUNT(*) AS count
FROM merchant_compliance
GROUP BY risk_level, kyc_status
ORDER BY risk_level, count DESC;

# 11. Review Status Distribution
SELECT review_status, COUNT(*) AS merchant_count
FROM merchant_compliance
GROUP BY review_status;

# 12. High Risk Merchants with Low Compliance
SELECT merchant_id, compliance_score, risk_level
FROM merchant_compliance
WHERE risk_level = 'High' AND compliance_score < 50
ORDER BY compliance_score ASC;

# 13. Address Proof Type Usage
SELECT address_proof_type, COUNT(*) AS usage_count
FROM merchant_compliance
GROUP BY address_proof_type
ORDER BY usage_count DESC;

# 14. Recent Onboarded Merchants
SELECT merchant_id, onboarding_date, risk_level, compliance_score
FROM merchant_compliance
ORDER BY onboarding_date DESC
LIMIT 10;
