# Reproduction Guide

## What can be run immediately

1. Install dependencies with `pip install -r requirements.txt`.
2. Open the notebooks with `jupyter lab`.
3. Notebook 04 can display the manuscript-supplied aggregate CSVs.
4. The remaining full analyses require case-level source data as described in `DATA_DICTIONARY.md`.

## What is needed for exact computational reproduction

- Exact frozen 195-row context-variant input and its SHA-256.
- Exact prompt template `P40-BOUNDED-COMPONENT-JUDGE-v1.0`.
- Original inference code and package/environment lockfile.
- Raw checkpoint JSONL and output CSV containing the 560 unique case-seed outputs.
- Original validation scripts and source-to-output traceability records.
- Hardware/runtime details and the exact model revision/cache provenance.

## Do not conflate historical and new runs

The manuscript reports 585 planned generations and 560 recovered outputs, of which 559 were parseable. The archive does not contain the raw 560 output records. Any new run must be stored in a new, clearly named directory and must not be used to fill historical missing runs unless a documented recovery procedure proves it is the same original generation.

## Suggested command-line checks

```bash
python src/data_audit.py data/private_or_author_supplied/context_variants.csv
```

For the output validation functions, use Notebook 03 or import `validate_rows` after converting source outputs to the documented canonical schema.
