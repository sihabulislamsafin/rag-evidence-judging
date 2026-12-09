# Data Dictionary and Input Contracts

## 1. Context-variant table (required for full context audit)

Canonical CSV columns expected by `src/data_audit.py`:

| Column | Meaning |
|---|---|
| `focal_claim_id` | Stable identifier for one focal claim |
| `condition` | Complete, Partial, Irrelevant, Absent, or Contradictory |
| `variant_id` | Unique identifier for one constructed context variant |
| `context` | Context text or approved placeholder |

The actual original table was not present in the provided ZIP. These are code input contracts, not a claim that the supplied source table used these exact column names.

## 2. Canonicalized model-output table

Expected columns for `src/validate_outputs.py` and `src/statistics.py`:

| Column | Meaning |
|---|---|
| `variant_id` | Context-variant identifier |
| `seed` | Sampling seed (11, 29, or 47) |
| `overall_label` | Deterministic overall verdict |
| `component_id` | Atomic claim component identifier |
| `component_label` | SUPPORTED, NOT_ESTABLISHED, CONTRADICTED, or AMBIGUOUS |
| `evidence_quote` | Exact supporting/contradicting quotation, or NONE |
| `passage_id` | Source passage identifier, or NONE |
| `raw_output` | Original model response (optional) |

The original raw 560-row outputs were not in the supplied ZIP. Do not fabricate them from manuscript summaries.

## 3. Supplied derived tables

- `data/derived/Phase3_19_Core_Statistics.csv`
- `data/derived/Phase3_19_Assigned_Condition_Concordance.csv`
- `data/derived/Phase3_19_Seed_Repeatability.csv`

These contain aggregate values copied from the supplied archive. They are not a substitute for case-level data and cannot independently reproduce every statistical test.
