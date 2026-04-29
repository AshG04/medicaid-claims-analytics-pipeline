# Medicaid Claims Data Quality and Utilization Analytics Pipeline

## Overview
This project is a Python and SQL work sample that demonstrates how I would process Medicaid-style administrative claims data for analytics, quality control, and research-ready reporting.

The project uses synthetic claims-style data only. It does not include any real patient, beneficiary, or protected health information.

## Purpose
Administrative data is often messy, incomplete, and difficult to use directly for research or decision-making. This project shows how I approach raw administrative files by validating records, identifying quality issues, cleaning claims data, categorizing services, and creating analytic outputs that can support policy and research teams.

## Tools Used
- Python
- pandas
- SQL
- Data quality checks
- ETL logic
- Administrative data processing

## What This Project Includes
- Claims data validation
- Duplicate claim checks
- Missing value checks
- Negative paid amount checks
- Provider and member validation
- Service category grouping
- Monthly utilization summary
- QA report output

## Files
- `claims_pipeline.py`: Python pipeline for cleaning claims data and generating QA outputs
- `claims_sql_queries.sql`: SQL queries for creating clean claims tables and utilization summaries
- `sample_claims_data.csv`: Synthetic sample claims data
- `qa_report_sample.csv`: Example quality-control output
- `utilization_summary_sample.csv`: Example monthly utilization summary output

## Why This Matters
For policy and research analytics, the quality of the analytic file is just as important as the final dashboard or report. This project demonstrates my approach to building reliable, documented, and reproducible data workflows from administrative data.

## Note
This is a work sample created for demonstration purposes using synthetic data. No real Medicaid, patient, beneficiary, or protected health information is included.
