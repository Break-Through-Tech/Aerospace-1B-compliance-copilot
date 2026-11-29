# SH-SRS-001 (version 1.0)

- **Evaluation scope:** DEMO
- **Generated at (UTC):** 2026-11-05T21:12:55Z
- **Method:** Tool-calling agent (gemini-3.6-flash) with retrieve_clause, check_requirement, and log_gap: searches the 62 addressable clauses in Chroma (all-MiniLM-L6-v2) with its own queries, plus 3 always-included clauses; citations limited to clauses it was shown and filled from addressable_clauses.csv; validated with report_schema.py

## Limitations

- Requirement reviews only; relationships, document findings, and SWE coverage are not generated yet.
- No NASA project compliance is determined from the SRS alone.
- Verdicts are LLM-generated and have not been checked by a human reviewer.

## Summary counts

| Quality status | Count |
| --- | ---: |
| NEEDS_REVIEW | 31 |
| ACCEPTABLE | 23 |

| Issue code | Count |
| --- | ---: |
| UNDEFINED_TERM | 20 |
| VAGUE_CRITERION | 12 |
| SCOPE_AMBIGUITY | 7 |
| UNSPECIFIED_RESPONSE | 3 |
| ESCAPE_CLAUSE | 1 |
| OVERLAP_CLARIFICATION | 1 |
| UNVERIFIABLE_ABSOLUTE | 1 |

## All requirements

| ID | Quality status | Issue codes | Primary SWE |
| --- | --- | --- | --- |
| SFMC-REQ-001 | ACCEPTABLE | — | — |
| SFMC-REQ-002 | ACCEPTABLE | — | — |
| SFMC-REQ-003 | ACCEPTABLE | — | — |
| [SFMC-REQ-004](#sfmc-req-004) | NEEDS_REVIEW | VAGUE_CRITERION, UNDEFINED_TERM | — |
| SFMC-REQ-005 | ACCEPTABLE | — | — |
| [SFMC-REQ-006](#sfmc-req-006) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| [SFMC-REQ-007](#sfmc-req-007) | NEEDS_REVIEW | VAGUE_CRITERION, SCOPE_AMBIGUITY | — |
| SFMC-REQ-008 | ACCEPTABLE | — | — |
| SFMC-REQ-009 | ACCEPTABLE | — | — |
| [SFMC-REQ-010](#sfmc-req-010) | NEEDS_REVIEW | UNSPECIFIED_RESPONSE | SWE-184 |
| [SFMC-REQ-011](#sfmc-req-011) | NEEDS_REVIEW | SCOPE_AMBIGUITY | — |
| SFMC-REQ-012 | ACCEPTABLE | — | — |
| SFMC-REQ-013 | ACCEPTABLE | — | — |
| [SFMC-REQ-014](#sfmc-req-014) | NEEDS_REVIEW | UNDEFINED_TERM | SWE-184 |
| [SFMC-REQ-015](#sfmc-req-015) | NEEDS_REVIEW | UNDEFINED_TERM | SWE-184 |
| [SFMC-REQ-016](#sfmc-req-016) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| SFMC-REQ-017 | ACCEPTABLE | — | — |
| [SFMC-REQ-018](#sfmc-req-018) | NEEDS_REVIEW | VAGUE_CRITERION, UNDEFINED_TERM | — |
| SFMC-REQ-019 | ACCEPTABLE | — | — |
| [SFMC-REQ-020](#sfmc-req-020) | NEEDS_REVIEW | UNDEFINED_TERM, SCOPE_AMBIGUITY | — |
| [SFMC-REQ-021](#sfmc-req-021) | NEEDS_REVIEW | VAGUE_CRITERION, UNDEFINED_TERM, UNSPECIFIED_RESPONSE | SWE-184 |
| SFMC-REQ-022 | ACCEPTABLE | — | — |
| SFMC-REQ-023 | ACCEPTABLE | — | — |
| SFMC-REQ-024 | ACCEPTABLE | — | — |
| [SFMC-REQ-025](#sfmc-req-025) | NEEDS_REVIEW | UNDEFINED_TERM, VAGUE_CRITERION | — |
| [SFMC-REQ-026](#sfmc-req-026) | NEEDS_REVIEW | UNDEFINED_TERM, SCOPE_AMBIGUITY | — |
| SFMC-REQ-027 | ACCEPTABLE | — | — |
| SFMC-REQ-028 | ACCEPTABLE | — | — |
| SFMC-REQ-029 | ACCEPTABLE | — | — |
| [SFMC-REQ-030](#sfmc-req-030) | NEEDS_REVIEW | VAGUE_CRITERION, UNDEFINED_TERM | — |
| SFMC-REQ-031 | ACCEPTABLE | — | SWE-184 |
| [SFMC-REQ-032](#sfmc-req-032) | NEEDS_REVIEW | UNDEFINED_TERM | SWE-184 |
| [SFMC-REQ-033](#sfmc-req-033) | NEEDS_REVIEW | UNDEFINED_TERM, VAGUE_CRITERION | SWE-184 |
| [SFMC-REQ-034](#sfmc-req-034) | NEEDS_REVIEW | UNDEFINED_TERM | SWE-184 |
| [SFMC-REQ-035](#sfmc-req-035) | NEEDS_REVIEW | SCOPE_AMBIGUITY, UNSPECIFIED_RESPONSE | SWE-184 |
| SFMC-REQ-036 | ACCEPTABLE | — | — |
| [SFMC-REQ-037](#sfmc-req-037) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| [SFMC-REQ-038](#sfmc-req-038) | NEEDS_REVIEW | SCOPE_AMBIGUITY, UNDEFINED_TERM, OVERLAP_CLARIFICATION | — |
| SFMC-REQ-039 | ACCEPTABLE | — | — |
| [SFMC-REQ-040](#sfmc-req-040) | NEEDS_REVIEW | UNVERIFIABLE_ABSOLUTE | — |
| [SFMC-REQ-041](#sfmc-req-041) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-042](#sfmc-req-042) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-043](#sfmc-req-043) | NEEDS_REVIEW | ESCAPE_CLAUSE | — |
| SFMC-REQ-044 | ACCEPTABLE | — | — |
| [SFMC-REQ-045](#sfmc-req-045) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| SFMC-REQ-046 | ACCEPTABLE | — | — |
| [SFMC-REQ-047](#sfmc-req-047) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| [SFMC-REQ-048](#sfmc-req-048) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-049](#sfmc-req-049) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-050](#sfmc-req-050) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| SFMC-REQ-051 | ACCEPTABLE | — | — |
| SFMC-REQ-052 | ACCEPTABLE | — | — |
| [SFMC-REQ-053](#sfmc-req-053) | NEEDS_REVIEW | UNDEFINED_TERM, SCOPE_AMBIGUITY | — |
| [SFMC-REQ-054](#sfmc-req-054) | NEEDS_REVIEW | UNDEFINED_TERM | — |

## Requirements needing review

### SFMC-REQ-004

> When the pilot selects a destination, the SFMC shall calculate a safe and efficient route to the destination.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-004 defines a software functionality but is unverifiable because 'efficient' is a vague subjective term and 'safe' relies on safety criteria that remain an open item in §11.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The term 'efficient' is a subjective degree word with no quantitative metrics, thresholds, or constraints (e.g., fuel consumption, time, or distance optimization targets), rendering the requirement unverifiable.
- **SRS quotes:**
  - "efficient" (§3.1, SFMC-REQ-004)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define quantifiable metrics for efficiency (e.g., minimum fuel consumption, shortest flight time, or shortest distance) in consultation with stakeholders.
- **Stakeholder input needed:** Yes

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement requires calculation of a 'safe' route, but the SRS does not define the criteria or constraints for route safety, explicitly leaving it as an unresolved open item.
- **SRS quotes:**
  - "safe" (§3.1, SFMC-REQ-004)
  - "Definition of a safe route." (§11, Open Item 1)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the explicit constraints, hazard avoidance parameters, and keep-out boundaries required for a route to be considered safe.
- **Stakeholder input needed:** Yes

### SFMC-REQ-006

> The autopilot shall deliver the spacecraft reasonably close to the selected destination.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-006 uses the vague criterion "reasonably close" without a measurable distance threshold, rendering the requirement unverifiable until stakeholders establish numeric bounds.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The phrase "reasonably close" relies on vague subjective terms without a measurable numerical boundary or distance tolerance (e.g., kilometers or meters), making the requirement unverifiable. Section 11 Open Item 2 acknowledges that the acceptable distance is not yet defined.
- **SRS quotes:**
  - "reasonably close" (§3.1, SFMC-REQ-006)
  - "Definition of an acceptable distance from a selected destination." (§11, Open Item 2)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify a quantitative distance threshold (e.g., within X kilometers of the selected destination coordinates) agreed upon by stakeholders to resolve Open Item 2.
- **Stakeholder input needed:** Yes

### SFMC-REQ-007

> The SFMC shall continuously monitor the status of the spacecraft's main engines.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-007 is a software requirement, but it contains vague criteria ('continuously') without a measurable sampling rate or update frequency, and lacks scope clarification regarding operational modes.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The term 'continuously' is vague and non-measurable for digital software, which operates at discrete execution intervals. Without a specified sampling rate, update frequency, or polling period, the monitoring performance cannot be verified.
- **SRS quotes:**
  - "continuously" (§3.2, SFMC-REQ-007)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify a precise quantitative sampling rate or update frequency (e.g., at least once every 100 milliseconds) for engine status monitoring. Stakeholders must define the required monitoring rate.
- **Stakeholder input needed:** Yes

#### Issue 2: SCOPE_AMBIGUITY

- **Severity:** MINOR
- **Explanation:** The requirement does not specify which operational modes (e.g., Standby, Manual Flight, Autopilot, Combat, Emergency as listed in §1.3) engine monitoring must take place in.
- **SRS quotes:**
  - "The SFMC shall continuously monitor the status of the spacecraft's main engines." (§3.2, SFMC-REQ-007)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Clarify whether engine status monitoring is required in all operational modes or only specific modes (such as active flight modes). Stakeholders should confirm mode applicability.
- **Stakeholder input needed:** Yes

### SFMC-REQ-010

> If the SFMC detects a failure of a main engine, it shall notify the pilot and take appropriate corrective action.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-010 contains an unspecified response defect by requiring the software to 'take appropriate corrective action' upon engine failure without defining the required behavior.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): SFMC-REQ-010 requires software mitigation for a main engine failure hazard, but leaves the specific safety control behavior unresolved by specifying 'appropriate corrective action'.
    - **SRS quotes:**
      - "take appropriate corrective action" (§3.2, SFMC-REQ-010)

#### Issue 1: UNSPECIFIED_RESPONSE

- **Severity:** CRITICAL
- **Explanation:** The requirement specifies a trigger (engine failure detection) but provides a placeholder phrase ('take appropriate corrective action') instead of defining the specific software response or recovery procedure.
- **SRS quotes:**
  - "take appropriate corrective action" (§3.2, SFMC-REQ-010)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.4](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact automated actions the SFMC software must perform upon detecting a main engine failure (e.g., rebalancing thrust across remaining engines, shutting down fuel flow to the failed engine, or transitioning the system to Emergency mode).
- **Stakeholder input needed:** Yes

### SFMC-REQ-011

> The SFMC shall display detected spacecraft within sensor range.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-011 specifies a software display function but suffers from scope ambiguity because it does not define which operational modes or specific display parameters apply.

#### Issue 1: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** The requirement states that the SFMC shall display detected spacecraft within sensor range, but it fails to specify which operational modes (§1.3) this requirement applies to (e.g., whether it is active in Standby, Manual Flight, Autopilot, Combat, or Emergency mode) or what specific data elements and display formats are required for detected spacecraft.
- **SRS quotes:**
  - "The SFMC shall display detected spacecraft within sensor range." (§3.3, SFMC-REQ-011)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Consult stakeholders to specify the operational modes in which target detection display is active and define the specific data fields, update criteria, and visual format for displaying detected spacecraft.
- **Stakeholder input needed:** Yes

### SFMC-REQ-014

> The SFMC shall prevent a weapon from firing unless the pilot has authorized weapons operation.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-014 defines a safety inhibit on weapon firing, but relies on the undefined term 'authorized weapons operation' to establish when firing is permitted.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement establishes a safety control/inhibit preventing weapon release unless authorized by the pilot. Because the authorization criteria are undefined, this represents a safety constraint with unresolved criteria.
    - **SRS quotes:**
      - "The SFMC shall prevent a weapon from firing unless the pilot has authorized weapons operation." (§3.3, SFMC-REQ-014)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement conditions the weapon fire inhibit on whether the pilot has 'authorized weapons operation', but the SRS does not define what actions, cockpit switch states, command sequences, or software arming states constitute authorization.
- **SRS quotes:**
  - "authorized weapons operation" (§3.3, SFMC-REQ-014)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.4](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the explicit criteria, control inputs, or software states (e.g., weapon arm switch, Combat mode selection) that establish pilot authorization for weapons operation.
- **Stakeholder input needed:** Yes

### SFMC-REQ-015

> The SFMC shall never permit the pilot to fire a weapon at a friendly spacecraft.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-015 defines a software requirement prohibiting weapon firing at friendly spacecraft, but uses the undefined term 'friendly spacecraft', whose classification criteria remain an open item (§11, Open Item 10).
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): SFMC-REQ-015 establishes a software safety control (weapon firing inhibit to prevent friendly fire/fratricide), but because the criteria for classifying friendly spacecraft remain unresolved in §11 Open Item 10, the strength is PARTIAL_CONTENT.
    - **SRS quotes:**
      - "The SFMC shall never permit the pilot to fire a weapon at a friendly spacecraft." (§3.3, SFMC-REQ-015)
      - "Criteria for determining whether a detected spacecraft is friendly or hostile." (§11, Open Item 10)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement restricts weapon firing based on target status as a 'friendly spacecraft', but the SRS does not define the criteria or identification mechanism to classify a spacecraft as friendly, as confirmed by §11, Open Item 10. Without explicit criteria, the behavior cannot be unambiguously implemented or tested.
- **SRS quotes:**
  - "friendly spacecraft" (§3.3, SFMC-REQ-015)
  - "Criteria for determining whether a detected spacecraft is friendly or hostile." (§11, Open Item 10)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Stakeholders must define the criteria or technical mechanisms (e.g., IFF transponder signal, fleet registry) used to classify a spacecraft as friendly, resolving §11 Open Item 10.
- **Stakeholder input needed:** Yes

### SFMC-REQ-016

> The targeting system shall be extremely accurate.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-016 relies on the vague term 'extremely accurate' without quantitative performance thresholds, making the targeting requirement unverifiable.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The phrase 'extremely accurate' is a subjective quality term without defined quantitative error bounds or measurable tolerance thresholds. This defect makes the requirement unverifiable and forces developers to make design assumptions regarding targeting precision, especially since §11, Open Item 7 explicitly identifies required targeting accuracy as unresolved.
- **SRS quotes:**
  - "extremely accurate" (§3.3, SFMC-REQ-016)
  - "Required targeting accuracy." (§11, Open Item 7)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify precise, measurable quantitative accuracy metrics (e.g., maximum allowable targeting position error or angular tolerance) once stakeholders resolve Open Item 7.
- **Stakeholder input needed:** Yes

### SFMC-REQ-018

> The SFMC shall clearly indicate which incoming threat represents the greatest danger to the spacecraft.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-018 specifies SFMC software behavior but uses the vague term 'clearly' and relies on the undefined concept 'greatest danger' without specifying threat prioritization rules or visual indication mechanisms.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The term 'clearly' is a subjective descriptor with no measurable threshold or specific presentation criteria (such as visual highlighting, dedicated UI placement, or priority list sorting), rendering the requirement unverifiable.
- **SRS quotes:**
  - "clearly" (§3.4, SFMC-REQ-018)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Replace 'clearly' with specific display mechanisms (e.g., visual highlighting, color coding, or displaying at the top of the threat list) and defined verification criteria.
- **Stakeholder input needed:** Yes

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement relies on 'greatest danger', but the SRS does not define the criteria or algorithm (e.g., time to impact, proximity, threat capability) used to quantify threat level or determine which threat is the greatest danger.
- **SRS quotes:**
  - "greatest danger" (§3.4, SFMC-REQ-018)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Stakeholders should define the operational rules and parameters (e.g., estimated time to impact, weapon type, proximity) used by the SFMC to calculate threat priority and determine which threat represents the greatest danger.
- **Stakeholder input needed:** Yes

### SFMC-REQ-020

> The SFMC shall automatically deploy countermeasures against incoming guided weapons when automatic defense is enabled.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-020 is a software requirement, but it relies on the undefined term 'automatic defense' and creates scope ambiguity regarding which operational modes permit automated countermeasure deployment.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement conditions deployment on 'automatic defense is enabled', but 'automatic defense' is not defined anywhere in the SRS. Operational modes defined in §1.3 (Standby, Manual Flight, Autopilot, Combat, Emergency) do not include 'automatic defense', making the governing mode or condition undefined.
- **SRS quotes:**
  - "automatic defense is enabled" (§3.4, SFMC-REQ-020)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define 'automatic defense' within the SRS (or clarify how it relates to Combat mode in §1.3) and specify the precise pilot controls or system conditions that enable and disable automated countermeasure deployment.
- **Stakeholder input needed:** Yes

#### Issue 2: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** It is ambiguous which operational modes or environmental conditions permit or restrict automatic countermeasure deployment, as 'automatic defense' is not mapped to any established system mode or state.
- **SRS quotes:**
  - "when automatic defense is enabled" (§3.4, SFMC-REQ-020)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact operational modes (e.g., Combat mode) and system states in which automatic countermeasure deployment is active.
- **Stakeholder input needed:** Yes

### SFMC-REQ-021

> The SFMC shall respond quickly to dangerous threats.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-021 requires software behavior but contains vague timing ('quickly'), an undefined threat classification ('dangerous threats'), and an unspecified response action ('respond').
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement specifies a software response to mitigate dangerous threats to the spacecraft, but its timing, threat criteria, and protective actions remain unresolved.
    - **SRS quotes:**
      - "The SFMC shall respond quickly to dangerous threats." (§3.4, SFMC-REQ-021)

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The term 'quickly' is a vague degree word without a quantitative response time limit or measurable latency constraint.
- **SRS quotes:**
  - "quickly" (§3.4, SFMC-REQ-021)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify an explicit maximum response time (e.g., within 500 milliseconds) for threat response.
- **Stakeholder input needed:** Yes

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The SRS does not define the category 'dangerous threats' or specify criteria for classifying detected threats as dangerous.
- **SRS quotes:**
  - "dangerous threats" (§3.4, SFMC-REQ-021)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define objective criteria for classifying threats as dangerous or reference a threat definition matrix.
- **Stakeholder input needed:** Yes

#### Issue 3: UNSPECIFIED_RESPONSE

- **Severity:** MAJOR
- **Explanation:** The required behavior 'respond' is generic and unspecified, failing to describe what action the software must execute upon detecting a threat.
- **SRS quotes:**
  - "respond" (§3.4, SFMC-REQ-021)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the required software response action (e.g., deploying countermeasures, raising an alert, or enabling defensive shields).
- **Stakeholder input needed:** Yes

### SFMC-REQ-025

> All important communications shall be securely encrypted.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-025 is a software requirement but has major defects: 'important communications' relies on an undefined category (Open Item 4), and 'securely encrypted' uses a vague quality term without defining required encryption standards or algorithms (Open Item 9).

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement restricts encryption to 'important communications', but the SRS does not define which communication types or categories count as important, leaving it as an unresolved open item.
- **SRS quotes:**
  - "important communications" (§3.5, SFMC-REQ-025)
  - "Definition of important communication." (§11, Open Item 4)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Explicitly enumerate the specific message types, channels, or severity levels that require encryption, or specify that all external communications must be encrypted, in coordination with stakeholders.
- **Stakeholder input needed:** Yes

#### Issue 2: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The modifier 'securely' is subjective and vague, omitting mandatory encryption algorithms, cipher strengths, or protocol standards required for implementation and verification.
- **SRS quotes:**
  - "securely encrypted" (§3.5, SFMC-REQ-025)
  - "Required cybersecurity algorithms and standards." (§11, Open Item 9)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact cryptographic standards, key lengths, and protocols (e.g., AES-256, TLS 1.3) required for secure communication encryption in consultation with security stakeholders.
- **Stakeholder input needed:** Yes

### SFMC-REQ-026

> The SFMC shall monitor the health of the Navigation, Propulsion, Weapons, Defensive, and Communications systems.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-026 requires the SFMC to monitor subsystem health, but 'health' is an undefined concept in the SRS and the requirement lacks operational scope, monitoring frequency, and input specifications.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement relies on the term 'health', which is not defined in the SRS. The specification does not state what parameters, status indicators, or failure criteria constitute the health of the Navigation, Propulsion, Weapons, Defensive, or Communications systems.
- **SRS quotes:**
  - "health" (§3.6, SFMC-REQ-026)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define specific health parameters, status signals, or built-in test (BIT) criteria for each subsystem in the SRS or interface control documentation.
- **Stakeholder input needed:** Yes

#### Issue 2: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** The requirement lacks operational scope and timing bounds: it does not specify the sampling rate, polling frequency, data inputs, or spacecraft modes in which monitoring must occur.
- **SRS quotes:**
  - "monitor the health of the Navigation, Propulsion, Weapons, Defensive, and Communications systems" (§3.6, SFMC-REQ-026)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the monitoring frequency (e.g., periodic polling interval), input data streams, and applicable operating modes for subsystem health monitoring.
- **Stakeholder input needed:** Yes

### SFMC-REQ-030

> The SFMC shall immediately notify the pilot of all critical faults.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-030 specifies software behavior but uses the vague timing term 'immediately' and relies on the undefined term 'critical faults' (Open Item 3).

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The term 'immediately' is a vague timing criterion without a defined latency threshold or maximum response time, rendering the timing constraint unmeasurable and unverifiable.
- **SRS quotes:**
  - "immediately" (§3.6, SFMC-REQ-030)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify a quantitative maximum notification latency or response time threshold (e.g., within 250 milliseconds).
- **Stakeholder input needed:** Yes

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement relies on the category 'critical faults', which is not defined in the specification or interface requirements, leaving the set of triggering conditions ambiguous. Section 11 explicitly lists this as Open Item 3.
- **SRS quotes:**
  - "critical faults" (§3.6, SFMC-REQ-030)
  - "Definition of critical fault." (§11, Open Item 3)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define explicit criteria or enumerate the specific fault conditions that classify as critical faults to resolve Open Item 3.
- **Stakeholder input needed:** Yes

### SFMC-REQ-032

> While operating in Emergency mode, the SFMC shall prioritize life-support, navigation, and propulsion functions over nonessential spacecraft functions.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-032 specifies software prioritization in Emergency mode, but relies on the undefined term 'nonessential spacecraft functions' and lacks measurable prioritization rules.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement defines a safety control intended to protect crew survival during emergency operation by prioritizing critical functions, but the scope and criteria for prioritizing against nonessential functions are unresolved.
    - **SRS quotes:**
      - "While operating in Emergency mode, the SFMC shall prioritize life-support, navigation, and propulsion functions over nonessential spacecraft functions." (§4, SFMC-REQ-032)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement mandates prioritizing certain functions over 'nonessential spacecraft functions', but the SRS never defines which subsystems or functions belong to the nonessential category, nor does it specify the rules or mechanisms for function prioritization.
- **SRS quotes:**
  - "nonessential spacecraft functions" (§4, SFMC-REQ-032)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define explicitly which spacecraft functions are classified as nonessential, and specify the measurable prioritization criteria and resource allocation mechanisms for Emergency mode.
- **Stakeholder input needed:** Yes

### SFMC-REQ-033

> If the spacecraft is seriously damaged, the SFMC shall automatically determine the safest destination.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-033 defines software behavior during emergency operation, but relies on the undefined trigger 'seriously damaged' and the vague criterion 'safest destination', rendering it unverifiable without stakeholder resolution.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): SFMC-REQ-033 specifies an emergency software response to spacecraft damage to mitigate hazards to the vehicle and crew, but the trigger conditions and safety criteria are incomplete.
    - **SRS quotes:**
      - "If the spacecraft is seriously damaged, the SFMC shall automatically determine the safest destination." (§4, SFMC-REQ-033)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'seriously damaged' is undefined in the SRS, with no specific subsystem fault criteria, damage thresholds, or health monitoring states provided to trigger this automatic capability.
- **SRS quotes:**
  - "seriously damaged" (§4, SFMC-REQ-033)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Consult stakeholders to formally define the specific sensor inputs, health status conditions, or fault thresholds that classify the spacecraft as 'seriously damaged'.
- **Stakeholder input needed:** Yes

#### Issue 2: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement uses the superlative 'safest destination' without defining objective, testable parameters or ranking algorithms for destination safety. This unresolved ambiguity is acknowledged in §11, Open Item 5.
- **SRS quotes:**
  - "safest destination" (§4, SFMC-REQ-033)
  - "Definition of a safe location during an emergency." (§11, Open Item 5)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Establish measurable criteria and metrics for evaluating destination safety in coordination with system stakeholders to resolve Open Item 5.
- **Stakeholder input needed:** Yes

### SFMC-REQ-034

> The SFMC shall be capable of automatically flying the spacecraft to a safe location during an emergency.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-034 uses the undefined term 'safe location' (acknowledged in §11, Open Item 5), rendering the emergency autopilot behavior unverifiable.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement specifies a software safety mitigation (automatically piloting the spacecraft to safety during an emergency), but the operational criteria and destination definitions remain incomplete.
    - **SRS quotes:**
      - "automatically flying the spacecraft to a safe location during an emergency" (§4, SFMC-REQ-034)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'safe location' is undefined, making it impossible to implement or verify where the autopilot should direct the spacecraft. The SRS explicitly lists this as an unresolved item in §11, Open Item 5.
- **SRS quotes:**
  - "safe location" (§4, SFMC-REQ-034)
  - "Definition of a safe location during an emergency." (§11, Open Item 5)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the quantitative parameters, conditions, or algorithms used to determine a 'safe location' during an emergency, resolving Open Item 5 in consultation with system safety stakeholders.
- **Stakeholder input needed:** Yes

### SFMC-REQ-035

> The pilot shall always be able to override automatic spacecraft controls.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-035 specifies a safety control for pilot override of automated software systems, but lacks details on which automated controls are included and what software response or mode transition occurs upon override.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): SFMC-REQ-035 establishes a safety control allowing operator override of automated software functions, but leaves the detailed software response and scope unresolved.
    - **SRS quotes:**
      - "override automatic spacecraft controls" (§4, SFMC-REQ-035)

#### Issue 1: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** The phrase 'automatic spacecraft controls' is ambiguous as it is unclear whether it applies strictly to flight autopilot (SFMC-REQ-005), emergency autopilot (SFMC-REQ-034), automated countermeasures (SFMC-REQ-020), or all automated software routines.
- **SRS quotes:**
  - "automatic spacecraft controls" (§4, SFMC-REQ-035)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact set of automated functions and operational modes to which the pilot override requirement applies.
- **Stakeholder input needed:** Yes

#### Issue 2: UNSPECIFIED_RESPONSE

- **Severity:** MAJOR
- **Explanation:** The requirement states that the pilot can override controls, but fails to specify the required software system response upon receiving an override signal (e.g., disengaging autopilot thruster commands, transitioning operating mode to Manual Flight, and alerting the pilot).
- **SRS quotes:**
  - "override automatic spacecraft controls" (§4, SFMC-REQ-035)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the exact sequence of actions and state transitions the SFMC software must perform when an override action is initiated by the pilot.
- **Stakeholder input needed:** Yes

### SFMC-REQ-037

> The SFMC shall respond to pilot commands without noticeable delay.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-037 uses the subjective phrase 'without noticeable delay' without providing a quantitative response time threshold, making the performance requirement unverifiable.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The phrase 'without noticeable delay' relies on the subjective term 'noticeable' without specifying a quantitative time limit or latency threshold. SWEHB 5.09 §3.2.2 requires precise, measurable metrics and warns against vague terms. Furthermore, §11 Open Item 8 indicates that the maximum response time has not yet been determined.
- **SRS quotes:**
  - "without noticeable delay" (§5, SFMC-REQ-037)
  - "Maximum acceptable response time for pilot commands." (§11, Open Item 8)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Stakeholders must define a measurable maximum response time limit (e.g., in milliseconds or seconds) for pilot command execution.
- **Stakeholder input needed:** Yes

### SFMC-REQ-038

> During normal operation, the SFMC shall update flight information displayed to the pilot at least 10 times per second.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-038 establishes a valid software performance requirement for display updates, but needs review due to scope ambiguity ('normal operation'), an undefined term ('flight information'), and an overlapping update rate constraint with SFMC-REQ-002.

#### Issue 1: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** The condition 'During normal operation' is ambiguous because SRS §1.3 defines five specific operating modes (Standby, Manual Flight, Autopilot, Combat, Emergency) without identifying which modes constitute 'normal operation'.
- **SRS quotes:**
  - "During normal operation" (§5, SFMC-REQ-038)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify which operating modes (e.g., Manual Flight, Autopilot, Combat) constitute normal operation for the 10 Hz display update rate.
- **Stakeholder input needed:** Yes

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'flight information' is not defined in the SRS, leaving it unclear which specific display parameters or data sets must be updated 10 times per second.
- **SRS quotes:**
  - "flight information" (§5, SFMC-REQ-038)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define 'flight information' or enumerate the specific display data fields subject to the 10 Hz update frequency requirement.
- **Stakeholder input needed:** Yes

#### Issue 3: OVERLAP_CLARIFICATION

- **Severity:** MAJOR
- **Explanation:** SFMC-REQ-038 requires updating flight information at least 10 times per second (every 100 ms), which overlaps with SFMC-REQ-002 requiring position updates every 500 ms (2 Hz), creating an inconsistency if spacecraft position is part of flight information.
- **SRS quotes:**
  - "update flight information displayed to the pilot at least 10 times per second" (§5, SFMC-REQ-038)
  - "update the displayed spacecraft position at least once every 500 milliseconds" (§3.1, SFMC-REQ-002)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Reconcile SFMC-REQ-038 with SFMC-REQ-002 to ensure consistent timing requirements for position updates and general flight information updates.
- **Stakeholder input needed:** Yes

### SFMC-REQ-040

> The SFMC software shall never crash during a mission.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-040 contains an unverifiable absolute claim that the software 'shall never crash', which cannot be established by finite testing.

#### Issue 1: UNVERIFIABLE_ABSOLUTE

- **Severity:** MAJOR
- **Explanation:** The requirement mandates that the SFMC software 'shall never crash', which represents an absolute claim over all potential inputs and mission states. No finite set of testing or analysis can prove that software will never crash under any condition.
- **SRS quotes:**
  - "shall never crash" (§6, SFMC-REQ-040)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Replace the absolute claim with verifiable reliability and fault-tolerance metrics or specific fault handling requirements after consulting with stakeholders.
- **Stakeholder input needed:** Yes

### SFMC-REQ-041

> If a recoverable software fault occurs, the SFMC shall recover automatically without requiring pilot intervention.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-041 relies on the undefined category 'recoverable software fault', making it impossible to determine which software faults require automatic recovery without stakeholder clarification.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement conditions its behavior on a 'recoverable software fault', but the SRS does not define which software faults, error conditions, or failure modes fall into the 'recoverable' category. Without clear categorization or definitions of recoverable faults, developers cannot implement specific recovery mechanisms and testers cannot verify compliance.
- **SRS quotes:**
  - "recoverable software fault" (§6, SFMC-REQ-041)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.9](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the specific categories or types of software faults that qualify as recoverable (or reference an error classification standard/table in the SRS), and specify the required recovery behavior and maximum allowable recovery time.
- **Stakeholder input needed:** Yes

### SFMC-REQ-042

> Recovery from a software fault shall not cause the loss of important mission data.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-042 defines software fault recovery behavior, but relies on the undefined term 'important mission data', making it unverifiable.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement mandates preserving 'important mission data' during software fault recovery, but the SRS never defines which data items, logs, or state parameters fall into the category of 'important mission data'. Without a precise definition, developers cannot implement data preservation mechanisms deterministically and verification cannot be performed.
- **SRS quotes:**
  - "important mission data" (§6, SFMC-REQ-042)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the explicit data items, logs, or state parameters (such as the mission log, fault log, or flight state parameters) that must be preserved across software fault recoveries, or state that all persistent mission data must be preserved.
- **Stakeholder input needed:** Yes

### SFMC-REQ-043

> If a spacecraft subsystem becomes unavailable, the SFMC shall continue operating using the remaining available systems whenever possible.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-043 contains an escape clause ('whenever possible') that excuses non-compliance and leaves degraded system behavior unverifiable.

#### Issue 1: ESCAPE_CLAUSE

- **Severity:** MAJOR
- **Explanation:** The phrase 'whenever possible' acts as an escape clause that excuses non-compliance, leaving the required degraded operation ambiguous and unverifiable.
- **SRS quotes:**
  - "whenever possible" (§6, SFMC-REQ-043)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Remove 'whenever possible' and explicitly define the specific degraded operational modes, redundant fallback paths, and system Shedding rules for each subsystem failure state in coordination with stakeholders.
- **Stakeholder input needed:** Yes

### SFMC-REQ-045

> The mission log shall record: - changes in operating mode, - pilot commands, - detected faults, - weapons firing events, - emergency events, and - communications with fleet command.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-045 defines software event logging functionality, but relies on the undefined term 'emergency events' without specifying what system occurrences qualify.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement mandates recording 'emergency events' in the mission log, but the SRS never defines what specific conditions, system triggers, or occurrences constitute an 'emergency event'.
- **SRS quotes:**
  - "emergency events" (§7, SFMC-REQ-045)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.3](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Stakeholders must define the specific conditions, triggers, or system occurrences that qualify as 'emergency events' for inclusion in the mission log.
- **Stakeholder input needed:** Yes

### SFMC-REQ-047

> The mission log shall contain sufficient storage for an entire mission.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-047 uses the vague criterion 'sufficient storage' without specifying measurable capacity bounds, leaving the storage requirement unverifiable.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement uses the subjective term 'sufficient storage' without defining a quantifiable capacity (such as storage size in megabytes/gigabytes or a minimum number of log entries). This leaves the required hardware resource utilization and storage bounds unverifiable. §11 Open Item 6 acknowledges that the mission-log storage capacity is an unresolved open item.
- **SRS quotes:**
  - "sufficient storage" (§7, SFMC-REQ-047)
  - "Required mission-log storage capacity." (§11, Open Item 6)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2.4](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify a quantitative capacity for the mission log storage (e.g., in megabytes or maximum number of logged events) based on the maximum expected mission duration (72 hours per SFMC-REQ-039) and logging rate. Resolving Open Item 6 with stakeholder input is required.
- **Stakeholder input needed:** Yes

### SFMC-REQ-048

> The SFMC shall verify that the pilot is authorized before enabling spacecraft operation.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-048 specifies software behavior for pilot verification, but uses the undefined term 'authorized' without defining the necessary authentication mechanisms or criteria.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The SRS does not define what criteria, credentials, or mechanisms (e.g., biometrics, password, security token) constitute an 'authorized' pilot or how verification is to be performed.
- **SRS quotes:**
  - "authorized" (§8, SFMC-REQ-048)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.1.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the authentication mechanisms, credential requirements, and authorization criteria used to verify pilot identity.
- **Stakeholder input needed:** Yes

### SFMC-REQ-049

> The SFMC shall reject unauthorized commands received through the spacecraft communications system.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-049 requires the SFMC to reject unauthorized commands, but the SRS leaves 'unauthorized commands' undefined without specifying authorization rules or authentication criteria.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement obligates the system to reject 'unauthorized commands', but the SRS does not define the criteria, authentication standards, credentials, or permission rules used to classify a command as authorized or unauthorized. Without defined authorization rules, the software requirement is unverifiable and forces design decisions.
- **SRS quotes:**
  - "unauthorized commands" (§8, SFMC-REQ-049)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the authorization rules, authentication mechanisms, and validation criteria for commands received via the communications system, or reference the relevant cybersecurity architecture specification.
- **Stakeholder input needed:** Yes

### SFMC-REQ-050

> The SFMC shall use state-of-the-art security techniques to protect the spacecraft from cyberattack.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-050 is a software requirement, but it relies on the vague term 'state-of-the-art security techniques' without specifying objective criteria or standards, making it unverifiable.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement uses the subjective phrase 'state-of-the-art security techniques' without providing objective criteria, measurable bounds, or specific security protocols/standards. This makes the requirement unverifiable and forces developers to guess the required security controls.
- **SRS quotes:**
  - "state-of-the-art security techniques" (§8, SFMC-REQ-050)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Stakeholders should define specific cybersecurity standards, encryption protocols, and access control mechanisms (referencing §11, Open Item 9) to replace 'state-of-the-art security techniques'.
- **Stakeholder input needed:** Yes

### SFMC-REQ-053

> Authorized maintenance personnel shall be able to install updated SFMC software while the spacecraft is in Standby mode.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-053 specifies software functionality for installing updates, but it relies on the undefined term 'Authorized maintenance personnel' and leaves scope ambiguous regarding whether updates are prohibited in other operating modes.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement relies on the term 'Authorized maintenance personnel', but the SRS does not define maintenance personnel roles, credentials, or authorization mechanisms.
- **SRS quotes:**
  - "Authorized maintenance personnel" (§9, SFMC-REQ-053)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define maintenance personnel roles and specify the authorization/authentication mechanism required to install software updates.
- **Stakeholder input needed:** Yes

#### Issue 2: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** It is ambiguous whether software updates are strictly prohibited in all operational modes other than Standby mode, or if Standby mode is merely one mode in which updates are permitted.
- **SRS quotes:**
  - "while the spacecraft is in Standby mode" (§9, SFMC-REQ-053)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify whether software updates must be inhibited in all non-Standby operational modes.
- **Stakeholder input needed:** Yes

### SFMC-REQ-054

> The SFMC shall verify the integrity and authenticity of a software update before installing it.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-054 requires verifying software update integrity and authenticity, but lacks defined cryptographic algorithms and verification standards, which are listed as an open item in §11, Open Item 9.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement mandates verifying the 'integrity and authenticity' of software updates, but the SRS does not define the cryptographic algorithms, digital signatures, checksums, or acceptance criteria required to perform this verification. §11, Open Item 9 confirms that cybersecurity algorithms and standards remain unresolved open items.
- **SRS quotes:**
  - "integrity and authenticity" (§9, SFMC-REQ-054)
  - "Required cybersecurity algorithms and standards." (§11, Open Item 9)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the required cryptographic algorithms, hash functions, digital signature standards, and error-handling behavior for software updates once stakeholders resolve §11, Open Item 9.
- **Stakeholder input needed:** Yes
