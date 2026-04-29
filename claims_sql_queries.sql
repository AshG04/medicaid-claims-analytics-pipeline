-- Medicaid Claims Data Quality and Utilization Analytics Pipeline
-- Synthetic work sample SQL queries

-- 1. Create a clean claims table with basic validity checks

CREATE TABLE clean_claims AS
SELECT
    claim_id,
    member_id,
    provider_id,
    service_date,
    service_code,
    paid_amount,
    CASE
        WHEN SUBSTR(service_code, 1, 2) = '01' THEN 'Inpatient'
        WHEN SUBSTR(service_code, 1, 2) = '02' THEN 'Outpatient'
        WHEN SUBSTR(service_code, 1, 2) = '03' THEN 'Professional'
        WHEN SUBSTR(service_code, 1, 2) = '04' THEN 'Pharmacy'
        WHEN SUBSTR(service_code, 1, 2) = '05' THEN 'Behavioral Health'
        ELSE 'Other'
    END AS service_category
FROM raw_claims
WHERE claim_id IS NOT NULL
  AND member_id IS NOT NULL
  AND provider_id IS NOT NULL
  AND service_date IS NOT NULL
  AND paid_amount >= 0;


-- 2. Identify duplicate claim IDs

SELECT
    claim_id,
    COUNT(*) AS duplicate_count
FROM raw_claims
GROUP BY claim_id
HAVING COUNT(*) > 1;


-- 3. Monthly utilization and cost summary

SELECT
    DATE_TRUNC('month', service_date) AS service_month,
    service_category,
    COUNT(DISTINCT claim_id) AS total_claims,
    COUNT(DISTINCT member_id) AS unique_members,
    SUM(paid_amount) AS total_paid,
    AVG(paid_amount) AS average_paid
FROM clean_claims
GROUP BY
    DATE_TRUNC('month', service_date),
    service_category
ORDER BY
    service_month,
    service_category;


-- 4. QA summary checks

SELECT
    COUNT(*) AS total_records,
    SUM(CASE WHEN claim_id IS NULL THEN 1 ELSE 0 END) AS missing_claim_id,
    SUM(CASE WHEN member_id IS NULL THEN 1 ELSE 0 END) AS missing_member_id,
    SUM(CASE WHEN provider_id IS NULL THEN 1 ELSE 0 END) AS missing_provider_id,
    SUM(CASE WHEN service_date IS NULL THEN 1 ELSE 0 END) AS missing_service_date,
    SUM(CASE WHEN paid_amount < 0 THEN 1 ELSE 0 END) AS negative_paid_amount
FROM raw_claims;
