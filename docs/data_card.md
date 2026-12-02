# Data Card: Compliance Copilot

What data the project uses, how it was collected, filtered, and labelled, and where it falls short.

## Overview

| Dataset | File | Rows | Built by |
|---|---|---|---|
| NASA clauses | `data/clauses.json` | 309 | `notebooks/01_extract_clauses.ipynb` |
| Clause annotations | `data/clause_annotations.csv` | 309 | Drafted with an LLM, checked by `notebooks/create_clause_annotations.py` |
| Addressable clauses | `data/addressable_clauses.csv` | 62 | `notebooks/02_filter_addressable_clauses.ipynb` |
| SRS requirements | `data/srs_requirements.csv` | 54 | `notebooks/05_finalize_filtering_dataframe.ipynb` |
| Answer key | `data/answer_key.csv` | 68 | `notebooks/06_build_answer_key.ipynb` |
| Benchmark and calibration | `data/benchmark/` | 37 cases, 11 with answers | Provided by our Challenge Advisor |

## Sources

| Source | Authority | Format | Retrieved |
|---|---|---|---|
| NPR 7150.2D, *NASA Software Engineering Requirements* (effective 2022-03-08) | Mandatory for NASA projects | PDF from NASA NODIS | 2026-09-23 |
| NASA Software Engineering Handbook (NASA-HDBK-2203), topic 5.09 *SRS - Software Requirements Specification* | Recommended practice | Saved HTML from swehb.nasa.gov | 2026-09-24 |
| Starhawk Mission Computer SRS (SH-SRS-001) | Provided with the challenge | Markdown, about 12 KB | Start of project |

Both NASA documents are public. The Handbook page was saved as HTML rather than printed to PDF, because printing captures only the open tab and topic 5.09 is split across seven tabs. The originals are in `data/sources/`; `data/sources/README.md` describes them.

The Starhawk SRS describes the mission computer of a fictional spacecraft. It is synthetic and was written with defects seeded on purpose, so it is useful for testing but is not a real NASA document.

## Curation

### 1. Clause extraction (309 clauses)

Notebook 01 splits both documents into clauses. Each clause has a `chunk_id`, its section, its SWE ID where there is one, its source URL, and a type:

| Source | Requirement | Note | Explanatory | Guidance | Total |
|---|---|---|---|---|---|
| NPR 7150.2D | 130 | 55 | 62 | 0 | 247 |
| SWE Handbook 5.09 | 0 | 0 | 0 | 62 | 62 |

A manual spot-check of 20 clauses against the original documents (`docs/manual_clause_spotcheck.csv`) found 17 correct and 3 extraction problems, all fixed in the parser: two pieces of body text read as section headings, and one line repeated at a PDF page break.

### 2. Annotation

Each clause was labelled with what it applies to (`applies_to` in `data/clause_annotations.csv`):

| Label | Meaning | Clauses |
|---|---|---|
| `PROCESS` | Project activities such as reviews, testing, and change tracking | 243 |
| `MULTIPLE` | Covers individual requirements, the SRS as a whole, and activities | 52 |
| `SET/SRS` | What belongs in the SRS and how requirements fit together | 14 |

These labels were drafted with an LLM (ChatGPT) and checked by `notebooks/create_clause_annotations.py`, which validates the file against `clauses.json`. They were not all reviewed by hand.

### 3. Filtering (62 addressable clauses)

Notebook 02 removes duplicates and `PROCESS` clauses, then keeps clauses about SRS content or requirement quality. A clause that needs evidence from other documents (plans, test reports, change logs, sign-offs) is dropped. If only part of a clause can be checked from an SRS, `review_note` says which part.

| Kept | Count |
|---|---|
| Handbook guidance | 52 |
| NPR requirements (SWE-052, 054, 134, 147, 184, 210) | 6 |
| NPR notes | 3 |
| NPR explanatory text | 1 |

Only 6 of the NPR's 130 requirement clauses can be checked from an SRS.

### 4. SRS parsing (54 requirements)

Notebook 05 parses the numbered requirements SFMC-REQ-001 to SFMC-REQ-054 into `data/srs_requirements.csv` with each requirement's ID, title, text, and section. The unnumbered "shall" statements in §2.1 are not parsed as requirements; the full report covers them as a document finding.

### 5. Embedding

Notebook 03 embeds the 62 clauses with sentence-transformers `all-MiniLM-L6-v2` into a Chroma store (`data/chroma_db/`, rebuilt each run and not in git). The model reads only the first 256 tokens, and 36 of the 62 clauses are longer, so clauses are split into pieces of at most 200 tokens (164 pieces). This raised retrieval of text late in a clause from 20 to 32 of 35 test queries.

## Labels and their distribution

### Labelling criteria

Requirement labels follow our Challenge Advisor's output contract (`contract/output_contract_v1.md`):

- `ACCEPTABLE`: no demonstrated writing defect. This is not a guarantee the requirement is perfect.
- `NEEDS_REVIEW`: at least one specific defect, shown with an exact quote from the SRS.
- `UNDETERMINED`: the SRS doesn't give enough information to judge.

A flagged requirement gets an issue code. The ones used in the answer key:

| Issue code | Meaning | Example |
|---|---|---|
| `VAGUE_CRITERION` | A degree word with no measurable bound | "reasonably close" (REQ-006) |
| `UNDEFINED_TERM` | Depends on a category the SRS never defines | "friendly spacecraft" (REQ-015) |
| `UNSPECIFIED_RESPONSE` | A trigger is given, but the response is a placeholder | "take appropriate corrective action" (REQ-010) |
| `SCOPE_AMBIGUITY` | Unclear which modes or conditions it applies to | "during normal operation" (REQ-038) |
| `UNVERIFIABLE_ABSOLUTE` | A universal claim no finite test can establish | |
| `ESCAPE_CLAUSE` | A qualifier that excuses non-compliance | "whenever possible" |
| `SAFETY_INTERACTION` | May interact with a safety function, with precedence unresolved | |

The full list of codes, including document-level codes, is in `notebooks/review_tools.py` (the `SYSTEM` prompt) and the contract.

### Answer key (68 cases)

| Scope | Cases | Possible outcomes |
|---|---|---|
| Single requirement | 54 | `ACCEPTABLE`, `NEEDS_REVIEW`, `UNDETERMINED` |
| Requirement pair | 3 | `NO_CONFIRMED_CONFLICT`, `NEEDS_CLARIFICATION`, `CONFIRMED_CONFLICT` |
| Whole document | 5 | `PRESENT`, `PARTIAL`, `MISSING`, `UNDETERMINED` |
| SWE coverage | 6 | `DOCUMENTED`, `PARTIAL_EVIDENCE`, `NO_SRS_EVIDENCE`, `NOT_ASSESSABLE` |

The requirement labels come from the team's manual review in weeks 1–2 (`docs/sprint-weeks-1-2/`), mapped to the contract's issue codes. Two claims from that review were corrected (REQ-002/038 and REQ-015/035 are not proven conflicts); notebook 06 explains why.

**Gap distribution (54 requirements)**

| Outcome | Count |
|---|---|
| `ACCEPTABLE` | 32 |
| `NEEDS_REVIEW` | 22 |

| Primary issue code (22 flagged) | Count |
|---|---|
| `VAGUE_CRITERION` | 9 |
| `UNDEFINED_TERM` | 8 |
| `UNSPECIFIED_RESPONSE` | 1 |
| `SCOPE_AMBIGUITY` | 1 |
| `UNVERIFIABLE_ABSOLUTE` | 1 |
| `ESCAPE_CLAUSE` | 1 |
| `SAFETY_INTERACTION` | 1 |

**Splits**

| Split | Requirements | Acceptable | Needs review | Notes |
|---|---|---|---|---|
| `CALIBRATION` | 7 | 1 | 6 | Our advisor published these answers; our key agrees with all 7 |
| `HOLDOUT` | 16 | 8 | 8 | Answers are ours until our advisor grades them; not used for tuning |
| `NOT_IN_BENCHMARK` | 31 | 23 | 8 | Not in the advisor's benchmark |

The 14 non-requirement cases split into 4 calibration and 10 holdout.

## Known issues and limitations

- **The answer key is the team's judgment**, except the 11 calibration answers from our advisor. Some labels are debatable; `docs/evaluation_report.md` lists requirements where the models' flags may be reasonable.
- **One synthetic SRS.** Results may not carry over to a real or larger requirements document.
- **Small evaluation set.** 16 holdout requirements and 14 non-requirement cases, so one case changes a score noticeably.
- **LLM-drafted annotations.** The `applies_to` labels were drafted with an LLM and not all reviewed by hand.
- **Extraction leftovers in `clauses.json`:** two title-only duplicate chunks (npr-1.2-explanatory-2 and npr-3.6-explanatory-2) and a table-of-contents fragment (npr-6.2-explanatory). None of them are among the 62 addressable clauses.
- **The Handbook website** (swehb.nasa.gov) has been returning errors since late November 2026. The saved copy in `data/sources/` and an [archived copy](https://web.archive.org/web/20261003160034/https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) still work.
