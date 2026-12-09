<div align="center">

# Small-Model RAG Evidence Judging under AI-Constructed Contexts

**An Exploratory Pilot of Component-Level Evidence Judgments and Seed Repeatability in Qwen3-4B**

Sihabul Islam Safin · Ferdous Ara

Department of Computer Science & Engineering, BGC Trust University Bangladesh, Chattogram, Bangladesh

![DOI](https://img.shields.io/badge/DOI-pending-lightgrey?logo=zenodo&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Model](https://img.shields.io/badge/model-Qwen3--4B-6B4FBB)
![Code license](https://img.shields.io/badge/code-MIT-green)
![Docs license](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey)

[Summary](#summary) · [Data](#data) · [Design](#study-design) · [Results](#principal-results-as-reported-in-the-manuscript) · [Reproduce](#reproducing-the-analysis) · [Limitations](#scope-and-limitations) · [Cite](#citation)

</div>

---

| | |
|---|---|
| **Repository** | `rag-evidence-judging` |
| **Status** | GitHub repository is currently private. Release `v1.0.1` is being prepared; public release and Zenodo deposit are pending rights verification. A DOI has not yet been assigned. |

## Contents

1. [Summary](#summary)
2. [Data](#data)
3. [Study design](#study-design)
4. [Principal results](#principal-results-as-reported-in-the-manuscript)
5. [Reproducing the analysis](#reproducing-the-analysis)
6. [Repository layout](#repository-layout)
7. [Outputs](#outputs)
8. [Reproducibility verification](#reproducibility-verification)
9. [Scope and limitations](#scope-and-limitations)
10. [Citation](#citation)
11. [Licensing](#licensing)

---

## Summary

This repository accompanies the manuscript:

> **Small-Model RAG Evidence Judging under AI-Constructed Contexts**

Retrieval-augmented generation depends on a model deciding whether the supplied context actually supports a claim. This pilot asks how a small open model, Qwen3-4B, makes component-level evidence judgments when the context around a focal claim is deliberately constructed in five different ways, and how repeatable those judgments are across three sampling seeds.

| Context condition | Description |
|---|---|
| **Complete** | Context designed to carry all the evidence for the focal claim. |
| **Partial** | Context designed to carry only part of the evidence. |
| **Irrelevant** | Context designed to be unrelated to the focal claim. |
| **Absent** | No supporting context supplied. |
| **Contradictory** | Context designed to conflict with the focal claim. |

Each focal claim is judged under all five conditions and three seeds (11, 29, 47). Judgments are returned as structured JSON and checked for parseability and technical validity.

---

## Data

The study uses **39 focal claims**, each expanded into five designed context variants, giving **195 planned variants**. Source passages are derived from RAGTruth.

The original 195-row variant table, the raw case-level outputs and the original prompt template were **not** part of the supplied Phase 3.19 ZIP archive. This repository therefore contains only the supplied manuscript materials, three figures and aggregate CSV summaries.

| | |
|---|---|
| **Included** | Manuscript, cover letter and review copies; three 300-dpi figures; aggregate CSV summaries in `data/derived/` |
| **Not included** | 195-row variant table; exact prompt template; raw 560-row output archive; original inference and analysis scripts; Phase 3.20 raw annotator workbooks |
| **Third-party text** | RAGTruth-derived passages are not redistributed unless permitted |

Field-level documentation is in [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md).

---

## Study design

| Element | Specification |
|---|---|
| Model | `Qwen/Qwen3-4B` |
| Resolved revision | `1cfa9a7208912126459214e8b04321603b3df60a` |
| Quantization | 4-bit NF4 with double quantization; FP16 computation |
| Hardware reported | NVIDIA Tesla T4 |
| Sampling | Temperature `0.7`, top-p `0.8`, top-k `20`, `max_new_tokens` 768 |
| Seeds | `11`, `29`, `47` |
| Design | 39 claims × 5 context conditions = 195 variants; 195 × 3 seeds = 585 planned generations |
| Output format | Structured JSON, checked for parseability and recorded technical conditions |

---

## Principal results (as reported in the manuscript)

| Stage | Count |
|---|---:|
| Focal claims | 39 |
| Planned context variants | 195 |
| Planned generations (variants × 3 seeds) | 585 |
| Recovered unique case-seed outputs | 560 |
| Parseable JSON outputs | 559 |
| Outputs passing all recorded technical checks | 551 |

These are manuscript-reported figures. The raw case-level outputs behind them are not in this repository, so the counts cannot be recomputed here. No missing generations are imputed or regenerated.

Assigned-condition concordance is an exploratory manipulation check, not human-ground-truth accuracy. Independent human reference labels were not collected for the 195 designed variants.

---

## Reproducing the analysis

Python 3.10 or later is recommended.

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
jupyter lab
```

Open the notebooks in numerical order:

| # | Notebook | Purpose | Needs author-supplied inputs |
|:-:|---|---|:-:|
| 1 | `01_dataset_and_context_audit.ipynb` | Audits the context-variant dataset and its structure | Yes |
| 2 | `02_qwen3_model_inference.ipynb` | Reproduction scaffold; requires the original prompt template and authorized 195-row input before inference | Yes |
| 3 | `03_structured_output_validation.ipynb` | Validates canonicalized component-level outputs and aggregation consistency | Yes |
| 4 | `04_statistical_analysis.ipynb` | Statistical analysis of condition-level judgments | — |
| 5 | `05_seed_repeatability.ipynb` | Repeatability across seeds 11, 29 and 47 | Yes |
| 6 | `06_visualization_and_tables.ipynb` | Visualization and table-generation scaffold | Yes |

Place authorized, shareable case-level files under `data/private_or_author_supplied/` (git-ignored by default; create the directory when needed). Do not add RAGTruth source passages or other third-party text unless redistribution is permitted.

Detailed notes are in [`docs/REPRODUCTION_NOTES.md`](docs/REPRODUCTION_NOTES.md).

---

## Repository layout

```text
rag-evidence-judging/
├── README.md
├── CITATION.cff
├── LICENSE                          # Mixed-license notice; see LICENSES/
├── LICENSES/
│   ├── MIT.txt                      # Python source and executable notebook code
│   └── CC-BY-4.0.md                 # Repository-authored documentation
├── requirements.txt
├── pyproject.toml
├── manuscript/                      # Manuscript, cover letter, review and audit copies
├── figures/                         # Three 300-dpi manuscript figures
├── data/
│   └── derived/                     # Supplied aggregate CSV summaries
├── notebooks/                       # Six notebooks, run in numerical order
├── src/                             # Reusable Python utilities
├── tests/                            # Basic aggregation tests
├── docs/                             # Data, reproduction, provenance and release notes
├── source_archive/                  # Supplied original submission ZIP
├── outputs/                          # Generated outputs (initially empty)
└── SHA256SUMS.txt                   # File-integrity checksums
```

---

## Outputs

The `outputs/` directory is empty on a fresh clone. Notebooks write generated tables and figures there.

New inference runs must be stored separately and must never be mixed with the historical 560 outputs. Repeated seed evaluations of the same variant must not be treated as independent records.

---

## Reproducibility verification

The notebooks and source files are a reproducibility-oriented implementation scaffold built from the method and settings described in the manuscript. They **do not** claim exact computational reproduction of the original run, because the original prompts, raw inputs, raw outputs and source scripts were not in the supplied archive.

A Phase 3.20 approval note records the authors' reported approval of a **50-variant sampled validation**. Annotator A had prior exposure to AI-assisted proposed labels, so the two annotation passes must not be described as fully independent or fully blinded. This validation does not establish human validation of all 195 variants.

---

## Scope and limitations

This is an exploratory pilot of a single 4B-parameter model on a small, purpose-built set of claims.

- Context conditions are AI-constructed, so they are designed manipulations, not naturally occurring retrieval failures.
- Concordance with the assigned condition is a manipulation check, not accuracy against human ground truth.
- Human validation covers a 50-variant sample only, and the annotation passes were not fully independent or blinded.
- 560 of 585 planned generations were recovered, and 551 passed all recorded technical checks.
- Results are for one model, one quantization setting and one prompt template. They do not generalize to other models or retrieval setups.
- Findings are not evidence of deployment readiness.

---

## Citation

A DOI has not yet been assigned. **Do not cite a placeholder DOI.** After Zenodo publication, replace the DOI placeholders in `CITATION.cff` and this README with the registered version DOI and concept DOI.

| Reference | DOI |
|---|---|
| Version-specific | Pending |
| Concept DOI (always the latest version) | Pending |

Please also cite RAGTruth alongside this repository where its material is used.

---

## Licensing

| Material | License |
|---|---|
| Python source code and executable notebook code | MIT, see [`LICENSES/MIT.txt`](LICENSES/MIT.txt) |
| Repository-authored documentation | CC BY 4.0, see [`LICENSES/CC-BY-4.0.md`](LICENSES/CC-BY-4.0.md) |
| Third-party datasets and passages (including RAGTruth-derived text) | Original licenses and permissions |
| Manuscript and figures | Not automatically relicensed; verify publisher and author redistribution rights |

Confirm rights before adding raw source passages or outputs that reproduce protected text. See [`docs/LICENSING_AND_RELEASE_CHECKLIST.md`](docs/LICENSING_AND_RELEASE_CHECKLIST.md).

---

## Contact

Corresponding author: Sihabul Islam Safin — sihabulislamsafin@bgctub.ac.bd
