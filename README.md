# Aerospace 1B: Compliance Copilot
---

### 👥 **Team Members**

| Name             | GitHub Handle | Contribution |
|------------------|---------------|--------------|
| Max Hu           | @maxwellhu9   | Answer key (06), LLM report generation (08), tool-calling agent (11), final evaluation (13), fixes to clause extraction and embeddings, task planning |
| Sonya Popov      | @sofia-popov  | Clause annotation script, clause retrieval (07), Markdown report and regression tests (10), project coordination |
| Lauren Nunez     | @laurn156     | Addressable-clause filter (02), Pydantic report schema and tests, full-SRS report sections (09) |
| Nima Sherpa      | @SoulNims     | Keyword baseline (04), baseline vs. RAG vs. agent evaluation (12) |
| Victor Silva     | @VSilva0806   | Source collection and clause extraction (01), Chroma vector store (03) |
| Erick Jacomes    | @EJacomes     | SRS parsing (05), README and data card |

---

## 🎯 **Project Highlights**

- Built a pipeline that reviews the 54 requirements in a software requirements specification (SRS) against NASA NPR 7150.2D and the NASA Software Engineering Handbook (topic 5.09), and writes the results in our advisor's `report.json` format.
- Compared three approaches: a keyword baseline with no LLM, a retrieval-augmented generation (RAG) pipeline, and a tool-calling agent (`retrieve_clause`, `check_requirement`, `log_gap`).
- On the 16 holdout requirements in our answer key, both LLM systems flagged every requirement the key marks as needing review (recall 1.00). Their errors were false positives.
- Every citation comes from a clause ID the model selected, so all citations refer to an existing NASA clause. A manual check of 20 sampled citations found 14 that support the claim, 6 that are on topic but don't address the specific issue, and none unrelated.
- The tool reviews the written requirements. It does not check whether software meets them, and every flag still needs review by an engineer.

---

## 👩🏽‍💻 **Setup and Installation**

```bash
git clone https://github.com/Break-Through-Tech/Aerospace-1B-compliance-copilot.git
cd Aerospace-1B-compliance-copilot
pip install -r requirements.txt
```

Open the notebooks in VS Code, Jupyter (`pip install notebook`), or Google Colab. No API key is needed to rerun the project: the Gemini responses are cached in `data/llm_cache/` (see [Reproduce the Results](#-reproduce-the-results)).

**Google Colab:** in a new notebook, run

```python
!git clone https://github.com/Break-Through-Tech/Aerospace-1B-compliance-copilot.git
%cd Aerospace-1B-compliance-copilot
!pip install -r requirements.txt
```

then open any notebook from the `notebooks/` folder. Each notebook finds the repo root by looking for `data/`, so it works from any folder inside the repo.

| Path | What's there |
|---|---|
| `data/sources/` | Original NASA documents: NPR 7150.2D (PDF) and SWE Handbook 5.09 (HTML) |
| `data/Starhawk Mission Computer SRS.md` | The SRS being reviewed |
| `data/clauses.json` | Every clause from both, labelled requirement / note / explanatory / guidance |
| `data/clause_annotations.csv` | Each clause labelled by whether an SRS can be checked against it |
| `notebooks/01_extract_clauses.ipynb` | Builds `clauses.json` from the sources |
| `notebooks/02_filter_addressable_clauses.ipynb` | Keeps the 62 clauses an SRS can be checked against → `data/addressable_clauses.csv` |
| `notebooks/03_build_vector_store.ipynb` | Embeds those clauses into a Chroma store → `data/chroma_db/` (not in git; run this first) |
| `notebooks/04_keyword_baseline.ipynb` | TF-IDF + keyword baseline → `data/baseline_predictions.csv` |
| `notebooks/05_finalize_filtering_dataframe.ipynb` | Parses the SRS → `data/srs_requirements.csv`, `data/requirement_clause_pairs.csv` |
| `notebooks/06_build_answer_key.ipynb` | Expected answers for evaluation → `data/answer_key.csv` |
| `notebooks/07_retrieve_relevant_clauses.ipynb` | Top 5 clauses per requirement → `data/rag_retrievals.csv` |
| `notebooks/08_generate_report.ipynb` | LLM (Gemini) result for each requirement → `data/report.json`, checked with `validate_report.py` |
| `notebooks/09_complete_full_report.ipynb` | Adds relationships, document findings, and SWE coverage to `data/report.json`, making it a `FULL_SRS` run. Run after 08 |
| `notebooks/10_generate_markdown_report.ipynb` | Readable version of the report → `data/report.md` |
| `notebooks/11_tool_calling_agent.ipynb` | Tool-calling agent (`retrieve_clause`, `check_requirement`, `log_gap`) → `data/report_agent.json`. Needs `data/chroma_db/` from notebook 03 |
| `notebooks/12_evaluate_baseline_rag_agent.ipynb` | Scores the keyword baseline, RAG, and agent against the answer key → `data/evaluation_results.csv`, `data/evaluation_by_requirement.csv` |
| `notebooks/13_final_evaluation.ipynb` | Final evaluation: scores the other report sections, groups errors by cause, checks a sample of citations, saves charts → `docs/evaluation_report.md`, `docs/figures/`. Run after 12 |
| `notebooks/review_tools.py` | Shared by 08 and 11: the draft format, prompt rules, and citation filling |
| `notebooks/report_schema.py` | Pydantic models for `report.json`, matching the output contract |
| `tests/` | Schema tests and regression tests on the real report; run `python -m pytest tests -v` from the repo root |
| `contract/` | Our advisor's output contract, JSON schema, sample report, and `validate_report.py` |
| `data/benchmark/` | Our advisor's benchmark inputs and calibration examples |
| `docs/data_card.md` | How the data was collected, filtered, and labelled |
| `docs/evaluation_report.md` | Evaluation report (contract §4): results by scope, error analysis, citation check, limitations |
| `docs/citation_check.csv` | Reviewer's check of 20 sampled citations against the clause text |
| `docs/manual_clause_spotcheck.csv` | Spot-check of 20 extracted clauses against NASA's source |
| `docs/sprint-weeks-1-2/` | Weeks 1–2 manual review of the SRS, plus the sprint instructions |

---

## 🏗️ **Project Overview**

This project is part of the **Break Through Tech AI Program's AI Studio**, where student teams work on applied AI problems with an industry advisor. Our Challenge Advisor works at NASA, and the project is built around NASA's public software engineering standards.

Before software is built for a NASA mission, its requirements are written down in a software requirements specification (SRS) and reviewed against NASA's standards. Review is mostly manual: someone has to read each requirement, find the relevant guidance, and decide whether the requirement is clear and testable enough. That takes time from a small group of experienced engineers.

We built a system that does a first-pass review of an SRS. For each requirement, it retrieves the most relevant clauses from NPR 7150.2D and the SWE Handbook, labels the requirement `ACCEPTABLE`, `NEEDS_REVIEW` or `UNDETERMINED`, names the issue, quotes the text that caused the flag, and cites the NASA clause behind it. The output follows the JSON contract our advisor gave us. We developed it in three stages: a keyword baseline with no LLM, a RAG pipeline, and a tool-calling agent.

The system reviews written requirements only. It can point out that a requirement is vague or uses an undefined term, but it cannot tell whether the software that implements the requirement is correct.

---

## 📊 **Data Exploration**

### Datasets

| Dataset | Source | Format | Size |
|---|---|---|---|
| NASA NPR 7150.2D, *Software Engineering Requirements* | NASA NODIS | PDF | 247 extracted clauses |
| NASA Software Engineering Handbook (NASA-HDBK-2203), topic 5.09 *SRS* | swehb.nasa.gov | Saved HTML | 62 extracted clauses |
| Starhawk Mission Computer SRS | Provided with the challenge | Markdown (about 12 KB) | 54 numbered requirements |
| Benchmark and calibration examples | Our Challenge Advisor | CSV | 37 cases, 11 with published answers |

The Starhawk SRS describes the mission computer of a fictional spacecraft and was written with defects seeded on purpose, such as vague criteria ("reasonably close"), undefined terms ("friendly spacecraft"), and placeholder responses ("take appropriate corrective action"). See [`docs/data_card.md`](docs/data_card.md) for how each dataset was built and labelled.

### Preprocessing

1. **Clause extraction (01).** We split both NASA documents into 309 clauses, each with a section number, a SWE ID where there is one, and a type: 130 requirements, 62 guidance, 62 explanatory, 55 notes.
2. **Filtering (02).** Most clauses describe project processes, such as holding code reviews or tracking changes, which can't be assessed from a requirements document. We kept the 62 clauses an SRS can be checked against: 52 Handbook guidance clauses and 10 from the NPR (6 requirements, 3 notes, 1 explanatory).
3. **SRS parsing (05).** We parsed the 54 numbered requirements into `data/srs_requirements.csv` with their IDs, titles, and sections.
4. **Answer key (06).** We wrote expected answers for 68 cases: all 54 requirements plus 3 requirement pairs, 5 document-level checks, and 6 SWE coverage summaries, following the benchmark's format.

### Findings from exploration

- **Most of the standard isn't checkable from an SRS.** Only 62 of 309 clauses apply, and only 6 of the NPR's 130 requirements.
- **Long clauses were invisible to search.** The embedding model (all-MiniLM-L6-v2) reads only the first 256 tokens, and 36 of the 62 clauses are longer. Splitting clauses into pieces of at most 200 tokens raised retrieval of text late in a clause from 20 to 32 of 35 test queries.
- **Similarity search matches topic, not defect.** A requirement about weapons retrieves weapons-related safety clauses, not the general guidance about avoiding undefined terms. That's why the RAG pipeline always adds three general writing guidelines to the retrieved clauses.
- **Defects are a minority.** In our answer key, 22 of 54 requirements need review and 32 are acceptable. The most common issues are vague criteria (9) and undefined terms (8).

![Data exploration](docs/figures/data_exploration.png)

*Left: clauses extracted from the two NASA documents (grey) and the 62 we kept (orange), by clause type. Almost all kept clauses are Handbook guidance; only 6 of the NPR's 130 requirements are about the SRS itself. Right: issue types for the 22 requirements our answer key flags. Vague criteria and undefined terms account for 17 of them. Generated by notebook 13.*

---

## 🧠 **Model Development**

There is no model training in this project. The work is in retrieval, prompting, output validation, and evaluation.

| System | How it works | LLM calls per requirement |
|---|---|---|
| Keyword baseline (04) | TF-IDF retrieves the 3 most similar clauses; keyword rules from our manual review flag vague terms such as "quickly" or "appropriate" | 0 |
| RAG pipeline (07, 08, 09) | Chroma retrieves the top 5 clauses for the requirement, plus 3 general writing guidelines; Gemini returns a structured result | 1 |
| Tool-calling agent (11) | Gemini decides what to search for with `retrieve_clause`, checks its draft with `check_requirement`, and saves it with `log_gap` | about 4.5 on average |

**Design choices**

- **LLM decides, code formats.** Gemini (`gemini-3.5-flash` through LangChain, with structured output) returns a label, issue code, supporting quotes, and the IDs of the clauses it relied on. Our code fills in each NASA citation from the clause ID, so citations can't refer to a clause that doesn't exist.
- **Validation and retries.** Pydantic models in `report_schema.py` check every result: quotes must appear in the SRS, citations must be among the 62 clauses, and an `ACCEPTABLE` result can't list issues. A failed check is sent back to the model, up to 3 attempts.
- **Caching.** Every Gemini response is saved in `data/llm_cache/`, so reruns are free and reproducible, and the prompt version is part of the cache path so old and new answers are never mixed.
- **Evaluation splits.** The benchmark has 7 requirement-level calibration cases with published answers and 16 holdout requirements. We wrote the prompt rules in general terms and didn't tune them on the holdout cases.

### Code highlights

| File | What it does |
|---|---|
| `notebooks/review_tools.py` | Shared code for notebooks 08, 09 and 11. `DraftReview` is the Pydantic schema Gemini must fill in; `to_review` rejects clause IDs the model wasn't given and fills in each NASA citation from the clause ID; `prompt_for` builds the prompt; `with_api_retries` handles rate limits. |
| `notebooks/report_schema.py` | Pydantic models for the output contract. `SrsEvidence.check_excerpt_in_srs` rejects any quote that isn't in the SRS, and `allowed_citations` limits citations to the 62 kept clauses. |
| `notebooks/08_generate_report.ipynb` | The RAG pipeline: one Gemini call per requirement, with failed checks sent back to the model (up to 3 attempts) and every answer cached in `data/llm_cache/`. |
| `notebooks/11_tool_calling_agent.ipynb` | The agent and its three tools: `retrieve_clause`, `check_requirement` and `log_gap`. |
| `notebooks/12_evaluate_baseline_rag_agent.ipynb`, `13_final_evaluation.ipynb` | Scores all three systems against the answer key, then the error analysis, citation check and figures. |
| `contract/validate_report.py`, `tests/` | Check `report.json` against our advisor's output contract and guard against regressions. |

---

## 📈 **Results & Key Findings**

Full details: [`docs/evaluation_report.md`](docs/evaluation_report.md).

**Requirement reviews, 16 holdout requirements**

| System | Matches the key | Precision | Recall | Missed |
|---|---|---|---|---|
| Keyword baseline | 15 of 16 | 1.00 | 0.88 | 1 |
| RAG pipeline | 15 of 16 | 0.89 | 1.00 | 0 |
| Tool-calling agent | 13 of 16 | 0.73 | 1.00 | 0 |

Precision and recall are for the `NEEDS_REVIEW` label. All three systems matched our advisor's 7 calibration verdicts. Across all 54 requirements, RAG matched the key on 46 and the agent on 45.

![Scorecard](docs/figures/scorecard.png)

**Other report sections (RAG only).** Relationships matched the key on 2 of 3, document findings on 4 of 5, and SWE coverage on 5 of 6.

**Key findings**

- **The LLM systems' errors were false positives.** The most common cause was asking for implementation detail, such as flagging REQ-052 for not defining a network protocol that would normally be specified in an interface document. Some undefined-term flags are debatable, since terms like "automatic defense" really aren't defined in the SRS.
- **The keyword baseline missed requirements with no keyword to match**, such as REQ-038 ("normal operation" isn't a defined mode).
- **RAG performed slightly better than the agent.** The one-requirement difference is within run-to-run variation, and the agent used about 4.5 times the model calls. The full SRS fits in the prompt, so extra searching adds little, and the agent's queries tended to confirm the issue it already suspected.
- **Citations exist and are mostly relevant.** In the 20 sampled citations, 14 support the claim and 6 are on topic but don't address the specific issue.

![Errors by cause](docs/figures/errors_by_reason.png)

These results are measured against our own answer key (except the 7 calibration answers), on a small test set, from a single run of each system.

---

## 🚀 **Next Steps**

**Limitations**

- The system reviews written requirements, not the software implementation.
- The answer key is ours, except for our advisor's calibration answers.
- Each system ran once, and LLM outputs can vary between runs.
- The holdout set is small (16 requirements), so one case changes a score noticeably.
- Every flag still needs review by an engineer.

**With more time, we would:**

- Have our advisor grade the holdout cases.
- Add a stricter rule or a second check before flagging, to reduce false positives.
- Run each requirement several times and take the majority label.
- Test the agent on larger documents and on conflicts between requirements, where searching should matter more.
- Try the pipeline on a real SRS and on another standard.

---

## 🔄 Reproduce the Results

To reproduce the project results, run the notebooks in numerical order from `01` through `13`.

Notebooks `08`, `09`, and `11` call Gemini, but their responses are cached in `data/llm_cache/`. A fresh clone can rerun these notebooks without an API key as long as the cached responses are present.

A `GOOGLE_API_KEY` in a `.env` file is only required if you want to regenerate an LLM response after deleting its corresponding cache file.

Notebook `11` also requires the Chroma vector store created by notebook `03` (`data/chroma_db/`).

Check the report against the output contract, and run the tests, from the repo root:

```bash
python contract/validate_report.py data/report.json
python -m pytest tests -v
```

---

## 📝 **License**

No open-source license has been applied. The NASA documents are public, and the Starhawk SRS, benchmark and output contract were provided by our Challenge Advisor for this project.

---

## 📄 **References**

- NASA, [NPR 7150.2D, *NASA Software Engineering Requirements*](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_) (2022).
- NASA, [Software Engineering Handbook, topic 5.09: SRS - Software Requirements Specification](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) (NASA-HDBK-2203). If the site is unavailable, use the [archived copy](https://web.archive.org/web/20261003160034/https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) or `data/sources/swehb_5.09_srs.html`.
- NASA, *Mars Climate Orbiter Mishap Investigation Board Phase I Report* (1999).
- Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks* (NeurIPS 2020).
- Libraries: [LangChain](https://python.langchain.com/), [Chroma](https://www.trychroma.com/), [sentence-transformers](https://www.sbert.net/) (all-MiniLM-L6-v2), [Pydantic](https://docs.pydantic.dev/), [scikit-learn](https://scikit-learn.org/).

---

## 🙏 **Acknowledgements**

Thank you to our Challenge Advisor, Mark Thiessen (NASA), for the output contract, benchmark, and feedback throughout the semester. Thank you also to Dr. Uohna, to our AI Studio coach, Sai Duddu, and to Break Through Tech for the AI Studio program.
