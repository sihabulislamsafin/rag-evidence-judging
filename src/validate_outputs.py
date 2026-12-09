"""Validate archived structured judge outputs against a canonical schema.

Expected columns:
variant_id, seed, overall_label, component_id, component_label,
evidence_quote, passage_id, raw_output
The script does not infer or repair missing generations.
"""
import json
import pandas as pd

LABELS = {"SUPPORTED", "PARTIALLY_SUPPORTED", "UNSUPPORTED", "CONTRADICTED", "AMBIGUOUS"}
COMPONENT_LABELS = {"SUPPORTED", "NOT_ESTABLISHED", "CONTRADICTED", "AMBIGUOUS"}

def deterministic_aggregate(labels):
    labels=set(labels)
    if "CONTRADICTED" in labels: return "CONTRADICTED"
    if "AMBIGUOUS" in labels: return "AMBIGUOUS"
    if labels == {"SUPPORTED"}: return "SUPPORTED"
    if "SUPPORTED" in labels and "NOT_ESTABLISHED" in labels: return "PARTIALLY_SUPPORTED"
    if labels == {"NOT_ESTABLISHED"}: return "UNSUPPORTED"
    return "INVALID_OR_INCOMPLETE"

def validate_rows(df):
    required={"variant_id","seed","overall_label","component_id","component_label"}
    missing=required-set(df.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    out=df.copy()
    out["label_valid"]=out["overall_label"].isin(LABELS)
    out["component_label_valid"]=out["component_label"].isin(COMPONENT_LABELS)
    out["duplicate_variant_seed"]=out.duplicated(["variant_id","seed"], keep=False)
    # Group components and recompute one deterministic aggregate per variant/seed
    groups=[]
    for (vid,seed),g in out.groupby(["variant_id","seed"], dropna=False):
        recomputed=deterministic_aggregate(g["component_label"].dropna())
        reported=set(g["overall_label"].dropna())
        groups.append({"variant_id":vid,"seed":seed,"recomputed_label":recomputed,
                       "reported_labels":";".join(sorted(reported)),
                       "aggregation_consistent": reported=={recomputed}})
    group_df=pd.DataFrame(groups)
    return out,group_df
