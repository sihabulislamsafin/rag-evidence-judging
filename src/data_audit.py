"""Integrity checks for the 195-variant RAG context design."""
from pathlib import Path
import pandas as pd

REQUIRED = {"focal_claim_id", "condition", "variant_id", "context"}

def audit_contexts(df):
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    report = {
        "rows": int(len(df)),
        "unique_variant_ids": int(df["variant_id"].nunique(dropna=True)),
        "duplicate_variant_ids": int(df["variant_id"].duplicated().sum()),
        "missing_variant_ids": int(df["variant_id"].isna().sum()),
        "missing_context_values": int(df["context"].isna().sum()),
        "unique_focal_claims": int(df["focal_claim_id"].nunique(dropna=True)),
        "condition_counts": df["condition"].value_counts(dropna=False).to_dict(),
    }
    report["row_count_matches_195"] = report["rows"] == 195
    report["five_conditions_per_claim"] = bool(
        (df.groupby("focal_claim_id")["condition"].nunique() == 5).all()
    )
    return report

def main():
    import argparse, json
    from io_utils import read_table
    p=argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("--output", default="outputs/context_audit.json")
    a=p.parse_args()
    result=audit_contexts(read_table(a.input))
    Path(a.output).parent.mkdir(parents=True, exist_ok=True)
    Path(a.output).write_text(json.dumps(result, indent=2, default=str))
    print(json.dumps(result, indent=2, default=str))
if __name__ == "__main__":
    main()
