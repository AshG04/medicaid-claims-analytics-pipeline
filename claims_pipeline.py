import pandas as pd
from pathlib import Path

DATA_DIR = Path(".")
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)


def load_claims(file_path: str) -> pd.DataFrame:
    claims = pd.read_csv(file_path)
    claims["service_date"] = pd.to_datetime(claims["service_date"], errors="coerce")
    return claims


def create_qa_report(claims: pd.DataFrame) -> pd.DataFrame:
    qa_results = {
        "total_records": len(claims),
        "missing_claim_id": claims["claim_id"].isna().sum(),
        "missing_member_id": claims["member_id"].isna().sum(),
        "missing_provider_id": claims["provider_id"].isna().sum(),
        "missing_service_date": claims["service_date"].isna().sum(),
        "negative_paid_amount": (claims["paid_amount"] < 0).sum(),
        "duplicate_claim_ids": claims.duplicated(subset=["claim_id"]).sum()
    }

    return pd.DataFrame([qa_results])


def clean_claims(claims: pd.DataFrame) -> pd.DataFrame:
    clean = claims.copy()

    clean = clean.dropna(subset=["claim_id", "member_id", "provider_id", "service_date"])
    clean = clean[clean["paid_amount"] >= 0]
    clean = clean.drop_duplicates(subset=["claim_id"])

    return clean


def assign_service_category(claims: pd.DataFrame) -> pd.DataFrame:
    category_map = {
        "01": "Inpatient",
        "02": "Outpatient",
        "03": "Professional",
        "04": "Pharmacy",
        "05": "Behavioral Health"
    }

    claims = claims.copy()
    claims["service_category"] = claims["service_code"].astype(str).str[:2].map(category_map)
    claims["service_category"] = claims["service_category"].fillna("Other")

    return claims


def create_utilization_summary(claims: pd.DataFrame) -> pd.DataFrame:
    claims = claims.copy()
    claims["service_month"] = claims["service_date"].dt.to_period("M").astype(str)

    summary = (
        claims.groupby(["service_month", "service_category"], as_index=False)
        .agg(
            total_claims=("claim_id", "count"),
            unique_members=("member_id", "nunique"),
            total_paid=("paid_amount", "sum"),
            average_paid=("paid_amount", "mean")
        )
    )

    return summary


def main():
    claims = load_claims("sample_claims_data.csv")

    qa_report = create_qa_report(claims)
    clean = clean_claims(claims)
    clean = assign_service_category(clean)
    utilization_summary = create_utilization_summary(clean)

    clean.to_csv(OUTPUT_DIR / "clean_claims.csv", index=False)
    qa_report.to_csv(OUTPUT_DIR / "qa_report_sample.csv", index=False)
    utilization_summary.to_csv(OUTPUT_DIR / "utilization_summary_sample.csv", index=False)

    print("Pipeline completed successfully.")
    print(f"Clean claim records: {len(clean)}")
    print("Outputs saved in the outputs folder.")


if __name__ == "__main__":
    main()
