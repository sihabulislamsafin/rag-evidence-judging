# Small-Model RAG Evidence Judging under AI-Constructed Contexts

**Authors:** Sihabul Islam Safin; Ferdous Ara  
**Affiliation:** Department of Computer Science & Engineering, BGC Trust University Bangladesh, Bangladesh  
**Status:** Research archive preparation package — DOI not yet assigned.

## Overview

This repository accompanies the exploratory pilot study *Small-Model RAG Evidence Judging under AI-Constructed Contexts*. The study examines how Qwen3-4B's component-level evidence judgments vary across five designed context conditions (complete, partial, irrelevant, absent, and contradictory), and how repeatable judgments are across three sampling seeds (11, 29, 47).

The manuscript reports 39 focal claims, 195 planned context variants, 585 planned generations, and 560 recovered unique case-seed outputs. It reports 559 parseable JSON outputs and 551 outputs passing all recorded technical checks. These are manuscript-reported results; the raw case-level model outputs and original input tables were not included in the supplied Phase 3.19 ZIP archive used to assemble this repository.

## Repository contents

- `manuscript/` — supplied manuscript, cover letter, and review copies.
- `figures/` — three supplied 300-dpi manuscript figures.
- `data/derived/` — supplied aggregate CSV summaries.
- `notebooks/` — six notebooks for data audit, inference prerequisites, structured-output checks, statistical analysis, seed repeatability, and visualizations.
- `src/` — reusable Python utilities supporting the notebooks.
- `docs/` — data dictionary, reproduction notes, Phase 3.20 approval/provenance note, and author submission checklist.
- `outputs/` — generated outputs directory (initially empty).

## Research design reported in the manuscript

- Model: `Qwen/Qwen3-4B`
- Resolved model revision: `1cfa9a7208912126459214e8b04321603b3df60a`
- Quantization: 4-bit NF4 double quantization; FP16 computation
- Hardware reported: NVIDIA Tesla T4
- Sampling: temperature 0.7, top-p 0.8, top-k 20, max_new_tokens 768
- Seeds: 11, 29, 47
- Planned: 195 variants × 3 seeds = 585 generations
- Recovered: 560 unique case-seed outputs; 559 parseable JSON outputs

## Quick start

Python 3.10 or later is recommended.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Open notebooks in numerical order. Notebooks 01, 03, 05, and 06 require author-supplied case-level inputs to execute the corresponding full analyses. Notebook 02 is a reproduction scaffold and intentionally refuses to run inference without the original approved prompt template and authorized 195-row input.

## Required private/author-supplied inputs

The provided ZIP did **not** contain:
1. the original 195-row context-variant table;
2. the exact original prompt template;
3. the raw 560-row checkpoint/output archive (JSONL/CSV);
4. the complete original inference and analysis source scripts;
5. the Phase 3.20 raw Annotator A/B workbooks and final merged record.

Place authorized, shareable files under `data/private_or_author_supplied/` (this directory is git-ignored by default) and consult `docs/DATA_DICTIONARY.md`. Do not add RAGTruth source passages or other third-party text unless redistribution is permitted.

## Reproduction and interpretation

The notebooks and source files are a reproducibility-oriented implementation scaffold based on the method and settings described in the supplied manuscript. They do not claim exact computational reproduction of the original run because the original prompts, raw inputs, raw outputs, and source scripts were not in the supplied archive. No missing generations are imputed or regenerated. New inference runs must be stored separately and must not be mixed with the historical 560 outputs.

The manuscript's assigned-condition concordance is an exploratory manipulation check, not human-ground-truth accuracy. The manuscript states that independent human reference labels were not collected for the 195 designed variants.

A Phase 3.20 approval note records the authors' reported approval of a 50-variant sampled validation. Annotator A had prior exposure to AI-assisted proposed labels; consequently, the two annotation passes must not be described as fully independent or fully blinded. This validation does not establish human validation of all 195 variants.

## Data and licensing

This repository uses a mixed-license arrangement:
- Python source code and executable notebook code: MIT (`LICENSES/MIT.txt`).
- Repository-authored documentation: CC BY 4.0 (`LICENSES/CC-BY-4.0.md`).
- Third-party datasets and passages: their original licenses/permissions.
- Manuscript and figures: not automatically relicensed; verify publisher and author redistribution rights.

RAGTruth-derived source passages and third-party material may be subject to redistribution restrictions. This archive includes only the files supplied in the Phase 3.19 ZIP and derived aggregate summaries. Confirm rights before adding raw source passages or outputs that reproduce protected text. See `LICENSE` and `docs/LICENSING_AND_RELEASE_CHECKLIST.md`.

## Citation

A DOI has not yet been assigned. Do not cite a placeholder DOI. After Zenodo publication, replace the DOI placeholders in `CITATION.cff` and this README with the registered version DOI and concept DOI.

## Contact

Corresponding author: Sihabul Islam Safin — sihabulislamsafin@bgctub.ac.bd
