"""Descriptive statistics for repeated-seed judge outputs."""
import pandas as pd
from sklearn.metrics import cohen_kappa_score

def seed_repeatability(df, label_col="overall_label"):
    required={"variant_id","seed",label_col}
    missing=required-set(df.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    wide=df.pivot_table(index="variant_id",columns="seed",values=label_col,aggfunc="first")
    complete=wide.dropna()
    rows=[]
    seeds=list(complete.columns)
    for i,a in enumerate(seeds):
        for b in seeds[i+1:]:
            rows.append({
                "seed_pair":f"{a} vs {b}",
                "n_variants":int(len(complete)),
                "exact_agreement":float((complete[a]==complete[b]).mean()),
                "cohen_kappa":float(cohen_kappa_score(complete[a],complete[b]))
            })
    return pd.DataFrame(rows), wide

def condition_summary(df, condition_col="condition", label_col="overall_label"):
    if condition_col not in df or label_col not in df:
        raise ValueError("Condition and label columns are required.")
    return pd.crosstab(df[condition_col],df[label_col],margins=True)
