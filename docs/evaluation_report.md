# Evaluation report

The evaluation report from contract §4 (`contract/output_contract_v1.md`) for the Starhawk SRS (SH-SRS-001, 54
requirements). Numbers come from `notebooks/12_evaluate_baseline_rag_agent.ipynb` and
`notebooks/13_final_evaluation.ipynb`; rerun them in that order to reproduce this page.

## Systems compared

| System | Notebook | How it decides | Output |
|---|---|---|---|
| Keyword baseline | 04 | TF-IDF for the 3 closest clauses, keyword rules for the verdict | `data/baseline_predictions.csv` |
| RAG | 08 + 09 | Top 5 clauses from Chroma plus 3 general rules, Gemini decides, code fills in citations | `data/report.json` (`FULL_SRS`) |
| Tool-calling agent | 11 | Gemini searches the clauses itself, checks its draft, then saves it | `data/report_agent.json` (requirement reviews only) |

All three are scored against `data/answer_key.csv` (68 cases). Its splits: 7 `CALIBRATION` requirements whose answers
our advisor published, 16 `HOLDOUT` requirements nothing was tuned on, and 31 `NOT_IN_BENCHMARK` requirements from the
team's own review.

## Results by scope

**Requirement reviews** (does the verdict, ACCEPTABLE or NEEDS_REVIEW, match the key?)

| System | All 54 | Holdout 16 | Precision | Recall | False flags | Missed | Issue code named |
|---|---|---|---|---|---|---|---|
| Keyword baseline | 52 (0.96) | 15 (0.94) | 1.00 | 0.91 | 0 | 2 | 19/22 |
| RAG | 46 (0.85) | 15 (0.94) | 0.73 | **1.00** | 8 | 0 | **22/22** |
| Agent | 45 (0.83) | 13 (0.81) | 0.71 | **1.00** | 9 | 0 | 21/22 |

Precision and recall are for NEEDS_REVIEW. All three systems match all 7 calibration verdicts.

**Other sections** (RAG report only; the baseline and agent don't produce them)

| Scope | Matches the key | Mismatches |
|---|---|---|
| Relationships | 2 of 3 | REL-003: report `NO_CONFIRMED_CONFLICT`, key `NEEDS_CLARIFICATION` |
| Document findings | 4 of 5 | DOC-003: report `PARTIAL`, key `MISSING` |
| SWE coverage | 5 of 6 | SWE-003 (SWE-184): report `DOCUMENTED`, key `PARTIAL_EVIDENCE` |

**Takeaways**

- The baseline has the highest agreement, but its keyword rules were written alongside the team review that makes up
  most of the key, so its score is optimistic. On the holdout it ties RAG.
- RAG and the agent catch every requirement the key flags. Their errors are all false flags.
- The agent doesn't beat RAG. The whole SRS fits in one prompt, so searching adds little information, and its own
  searches tend to look for the problem it already suspects.

![Scorecard](figures/scorecard.png)

## Error analysis

![Errors by reason](figures/errors_by_reason.png)

**False negatives (baseline only)**

| Requirement | Why it was missed |
|---|---|
| REQ-038 "During normal operation, the SFMC shall update flight information... at least 10 times per second." | "Normal operation" isn't one of the SRS's defined modes, but nothing in the sentence is a vague word a keyword rule can match. |
| REQ-041 "If a recoverable software fault occurs, the SFMC shall recover automatically..." | "Recoverable" is defined only by the fact that recovery is possible (circular). No trigger word. |

**False positives (RAG and agent), grouped by cause**

| Cause | Requirements | Example |
|---|---|---|
| Asks for implementation detail | REQ-048, 049, 052, 054 (both); REQ-053 (agent) | REQ-052 "communicate... using the Starhawk spacecraft data network": flagged because the network's protocol isn't defined, though that belongs in an interface document, not the requirement. |
| Actor as subject | REQ-031, 053 (RAG) | REQ-031 "The pilot shall be able to place the SFMC into Emergency mode...": flagged for "pilot shall" wording, which the key treats as style. |
| Asks for an unstated edge case or mode | REQ-005 (RAG), REQ-011 (agent) | REQ-005 Autopilot "follow the selected route": flagged for not saying what happens with no route selected. |
| Undefined-term flag (debatable) | REQ-026 (both); REQ-014, 020, 045 (agent) | REQ-020 "when automatic defense is enabled": "automatic defense" really isn't defined anywhere in the SRS. |

The debatable group may be findings the key missed rather than errors. "Health" (REQ-026), "automatic defense"
(REQ-020) and "emergency events" (REQ-045) are never defined in the SRS. These are open questions for our advisor.

## Citation check

Every citation in all three outputs points to a real clause (notebook 12). To check whether the cited clause actually
**supports** the claim (contract §3 rule 3), 20 of the RAG report's 74 issue citations were sampled at random (seed 0)
and each was read against the clause text. Details: `docs/citation_check.csv`.

| Verdict | Count |
|---|---|
| Supports: the clause states the principle behind the issue | 14 |
| Partly: right topic, but not this kind of defect | 6 |
| Does not support | 0 |

The "partly" citations share a cause: retrieval matches a requirement's topic (fault management, control systems, I/O)
rather than its defect, so the clause covers the right area of the Handbook but not the rule that was broken. One
(REQ-049) would be better supported by the security clause (§3.2.1.8) than the I/O clause it cites (§3.2.1.7).

![Scope results and citation check](figures/scope_and_citations.png)

## Limitations

- **The answer key is the team's own.** Only the 7 requirement-level calibration answers (and 4 calibration cases for
  the other sections) come from our advisor. Holdout scores use our answers until our advisor grades the holdout.
- **One run per system.** LLM answers can change between runs; the 1-requirement gap between RAG and the agent is
  within that variation.
- **Small sample sizes.** 16 holdout requirements and 14 non-requirement cases, so one case moves a score by 6 to 33
  percentage points.
- **The citation check covers 20 of 74 citations** in the RAG report only, judged by one reviewer.
- **The agent report covers requirement reviews only**; relationships, document findings, and SWE coverage are scored
  for RAG alone.
- **No compliance verdicts.** The SRS alone can't show whether a NASA project complied with NPR 7150.2D; every SWE
  summary is `NOT_DETERMINED`, and process SWEs (053, 054, 055) are `NOT_ASSESSABLE`.
