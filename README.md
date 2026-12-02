# Aerospace 1B
---

### 👥 **Team Members**


| Name             | GitHub Handle | Contribution                                                             |
|------------------|---------------|--------------------------------------------------------------------------|
| Sonya Popov      | @sofia-popov  | Data exploration, visualization, overall project coordination            |
| Victor Silva     | @VSilva0806   | Data collection, exploratory data analysis (EDA), dataset documentation  |
| Nima Sherpa      | @SoulNims     | Data preprocessing, feature engineering, data validation                 |
| Erick Jacomes    | @EJacomes     | Model selection, hyperparameter tuning, model training and optimization  |
| Max Hu           | @maxwellhu9   | Model evaluation, performance analysis, results interpretation           |
| Lauren Nunez     | @laurn156     | Model evaluation, performance analysis, results interpretation           |

---

## 🎯 **Project Highlights**

**Example:**

- AI-Powered Compliance Auditing: Automates first-pass review of software requirements against NASA engineering standards.
- Progressive AI Architecture: Evolves from a traditional rule/keyword-based baseline → deterministic RAG pipeline → tool-calling LLM agent.
- Grounded Decisions: Every compliance verdict is tied to a specific NASA NPR 7150.2 clause to reduce unsupported or hallucinated judgments.
- Structured Compliance Classification: Categorizes requirements as ACCEPTABLE / NEEDS_REVIEW / UNDETERMINED and produces machine-readable results.
- Agentic Workflow: Uses specialized tools such as retrieve_clause, check_requirement, and log_gap to orchestrate the auditing process.
- Automated Audit Reports: Generates structured JSON and Markdown gap reports identifying potential compliance issues.
- Benchmark-Driven Evaluation: Measures precision, recall, and citation groundedness against a human-labeled ground-truth dataset.
- Real-World Applicability: Designed around aerospace compliance, with an architecture that could potentially generalize to other regulated domains such as MedTech and FinTech GRC.

---

## 👩🏽‍💻 **Setup and Installation**

```bash
git clone https://github.com/Break-Through-Tech/Aerospace-1B-compliance-copilot.git
cd Aerospace-1B-compliance-copilot
pip install -r requirements.txt
```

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
| `notebooks/08_generate_report.ipynb` | LLM (Gemini) verdict for each requirement → `data/report.json`, checked with `validate_report.py`. Needs `GOOGLE_API_KEY` in a `.env` file |
| `notebooks/09_complete_full_report.ipynb` | Adds relationships, document findings, and SWE coverage to `data/report.json`, making it a `FULL_SRS` run. Run after 08 |
| `notebooks/11_tool_calling_agent.ipynb` | Tool-calling agent (`retrieve_clause`, `check_requirement`, `log_gap`) → `data/report_agent.json`. Needs `data/chroma_db/` from notebook 03 and `GOOGLE_API_KEY` |
| `notebooks/12_evaluate_baseline_rag_agent.ipynb` | Scores the keyword baseline, RAG, and agent against the answer key → `data/evaluation_results.csv`, `data/evaluation_by_requirement.csv`. No API key needed |
| `notebooks/13_final_evaluation.ipynb` | Final evaluation: scores the other report sections, groups errors by cause, checks a sample of citations, saves charts → `docs/evaluation_report.md`, `docs/figures/`. Run after 12 |
| `notebooks/review_tools.py` | Shared by 08 and 11: the draft format, prompt rules, and citation filling |
| `notebooks/report_schema.py` | Pydantic models for `report.json`, matching the output contract |
| `tests/` | Tests for `report_schema.py`; run `python -m pytest tests -v` from the repo root |
| `contract/` | Mark's output contract, JSON schema, sample report, and `validate_report.py` |
| `data/benchmark/` | Mark's benchmark inputs and calibration examples |
| `docs/evaluation_report.md` | Evaluation report (contract §4): results by scope, error analysis, citation check, limitations |
| `docs/citation_check.csv` | Reviewer's check of 20 sampled citations against the clause text |
| `docs/manual_clause_spotcheck.csv` | Spot-check of 20 extracted clauses against NASA's source |
| `docs/sprint-weeks-1-2/` | Weeks 1–2 manual review of the SRS, plus the sprint instructions |

---

## 🏗️ **Project Overview**

This project is part of the **Break Through Tech AI Program's AI Studio**, where student teams apply machine learning and AI techniques to real-world industry problems. Our project focuses on developing an AI-powered **Compliance Copilot** for software engineering requirements.

The objective of the project is to create a system that can evaluate software requirements against established engineering compliance standards. We are using **NASA NPR 7150.2**, a software engineering requirements standard, as the primary compliance standard. The project will progress from an initial non-LLM baseline to a Retrieval-Augmented Generation (RAG) system and eventually a tool-calling LLM agent capable of retrieving relevant clauses, checking individual requirements, identifying compliance gaps, and generating structured audit reports.

Compliance review is especially important in safety-critical and highly regulated industries such as aerospace, medical technology, and financial infrastructure. Requirements may need to be manually reviewed against extensive engineering standards, making the process time-consuming and dependent on domain experts. The Compliance Copilot aims to support this process by providing a faster and more structured first-pass review while grounding its conclusions in specific clauses from the relevant standard. This could help engineers identify potential compliance gaps earlier and make the review process more efficient and transparent.


---

## 📊 **Data Exploration**

**You might consider describing the following (as applicable):**

* The dataset(s) used: origin, format, size, type of data
* Data exploration and preprocessing approaches
* Insights from your Exploratory Data Analysis (EDA)
* Challenges and assumptions when working with the dataset(s)

### Datasets

The project uses several sources related to NASA software engineering requirements:

* **NASA NPR 7150.2D – Software Engineering Requirements:** The primary compliance standard used by the project. It contains numbered and structured software engineering requirements that serve as the reference for evaluating software requirements.
* **NASA Software Engineering and Assurance Handbook:** Provides additional guidance and context for interpreting software engineering requirements.
* **Synthetic Software Requirements (SRS) Dataset:** A collection of software requirements used as inputs for the compliance auditing system. The dataset includes examples designed to represent both compliant requirements and requirements containing potential compliance gaps.

The project data is primarily text-based and is stored or processed in formats including **PDF, plain text, CSV, and JSON**. The overall dataset is relatively small and can be processed using standard Python tools and Google Colab.

### Data Exploration

* 


**Potential visualizations to include:**

* Plots, charts, heatmaps, feature visualizations, sample dataset images

---

## 🧠 **Model Development**

**You might consider describing the following (as applicable):**

* Model(s) used (e.g., CNN with transfer learning, regression models)
* Feature selection and Hyperparameter tuning strategies
* Training setup (e.g., % of data for training/validation, evaluation metric, baseline performance)
For the full breakdown by scope, error analysis, and citation verification, see [`docs/evaluation_report.md`](docs/evaluation_report.md).

### Headline Metrics

| Approach | Precision | Recall | F1 Score | Citation Groundedness |
|---|---|---|---|---|
| **TF-IDF / Keyword Baseline** (`04`) | `XX.X%` | `XX.X%` | `XX.X%` | — |
| **Deterministic RAG Pipeline** (`07`–`09`) | `XX.X%` | `XX.X%` | `XX.X%` | `XX.X%` (`X/20` sampled) |
| **Tool-Calling LLM Agent** (`11`) | `XX.X%` | `XX.X%` | `XX.X%` | `XX.X%` (`X/20` sampled) |

### Key Takeaways

- **Progressive Gains Across Architectures:** Compare how moving from rule/keyword matching to clause-grounded RAG and tool calling (`retrieve_clause`, `check_requirement`, `log_gap`) changes classification performance across `ACCEPTABLE`, `NEEDS_REVIEW`, and `UNDETERMINED` verdicts.
- **Citation Grounding & Error Modes:** Summarize findings from `docs/citation_check.csv` and the error-cause grouping in `notebooks/13_final_evaluation.ipynb` (for example, missed clauses in the 62-clause addressable set, ambiguous SRS wording, or edge cases in SWE Handbook guidance).
- **Full-Report Scope:** Note `FULL_SRS` coverage (relationships, document-level findings, and SWE coverage added in notebook `09`) and any schema/contract checks passed via `validate_report.py`.

![Evaluation Scorecard](docs/figures/scorecard.png)

---

## 📈 **Results & Key Findings**

**You might consider describing the following (as applicable):**

* Performance metrics (e.g., Accuracy, F1 score, RMSE)
* How your model performed
* Insights from evaluating model fairness

**Potential visualizations to include:**

* Confusion matrix, precision-recall curve, feature importance plot, prediction distribution, outputs from fairness or explainability tools

* 

---

## 🚀 **Next Steps**

**You might consider addressing the following (as applicable):**

* What are some of the limitations of your model?
* What would you do differently with more time/resources?
* What additional datasets or techniques would you explore?

---

## 🔄 Reproduce the Results

To reproduce the project results, run the notebooks in numerical order from `01` through `12`.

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

Specify how your project can be used by others. Choose an appropriate license and link it here (e.g., MIT, Apache 2.0). Make sure your Challenge Advisor approves of the selected license type. 

**Example:**
This project is licensed under the MIT License.

---

## 📄 **References** (Optional but encouraged)

Cite relevant papers, articles, or resources that supported your project.

---

## 🙏 **Acknowledgements** (Optional but encouraged)

Thank your Challenge Advisor, host company representatives, TA, and others who supported your project.
