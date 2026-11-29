# SH-SRS-001 (version 1.0)

- **Evaluation scope:** FULL_SRS
- **Generated at (UTC):** 2026-11-11T23:26:50Z
- **Method:** RAG: top-5 clauses retrieved from Chroma (all-MiniLM-L6-v2) plus 3 always-included clauses; verdicts by gemini-3.5-flash (served by the API as gemini-3.6-flash) with structured output; citations filled from addressable_clauses.csv; validated with report_schema.py; relationships, document findings, and SWE coverage by gemini-3.5-flash in notebook 09 (one call per section, whole SRS in context), citations filled from addressable_clauses.csv

## Limitations

- No NASA project compliance is determined from the SRS alone.
- Verdicts are LLM-generated and have not been checked by a human reviewer.
- Relationships cover only the three benchmark requirement pairs; other pairs were not compared.

## Summary counts

| Quality status | Count |
| --- | ---: |
| NEEDS_REVIEW | 30 |
| ACCEPTABLE | 24 |

| Issue code | Count |
| --- | ---: |
| UNDEFINED_TERM | 16 |
| VAGUE_CRITERION | 14 |
| SCOPE_AMBIGUITY | 4 |
| ALLOCATION_UNCLEAR | 3 |
| UNSPECIFIED_RESPONSE | 2 |
| ESCAPE_CLAUSE | 1 |
| OTHER | 1 |
| SAFETY_INTERACTION | 1 |
| UNVERIFIABLE_ABSOLUTE | 1 |

## All requirements

| ID | Quality status | Issue codes | Primary SWE |
| --- | --- | --- | --- |
| SFMC-REQ-001 | ACCEPTABLE | — | — |
| SFMC-REQ-002 | ACCEPTABLE | — | — |
| SFMC-REQ-003 | ACCEPTABLE | — | — |
| [SFMC-REQ-004](#sfmc-req-004) | NEEDS_REVIEW | VAGUE_CRITERION, UNDEFINED_TERM | — |
| [SFMC-REQ-005](#sfmc-req-005) | NEEDS_REVIEW | SCOPE_AMBIGUITY | — |
| [SFMC-REQ-006](#sfmc-req-006) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| [SFMC-REQ-007](#sfmc-req-007) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| SFMC-REQ-008 | ACCEPTABLE | — | — |
| SFMC-REQ-009 | ACCEPTABLE | — | — |
| [SFMC-REQ-010](#sfmc-req-010) | NEEDS_REVIEW | UNSPECIFIED_RESPONSE | SWE-184 |
| SFMC-REQ-011 | ACCEPTABLE | — | — |
| SFMC-REQ-012 | ACCEPTABLE | — | — |
| SFMC-REQ-013 | ACCEPTABLE | — | — |
| SFMC-REQ-014 | ACCEPTABLE | — | SWE-184 |
| [SFMC-REQ-015](#sfmc-req-015) | NEEDS_REVIEW | UNDEFINED_TERM | SWE-184 |
| [SFMC-REQ-016](#sfmc-req-016) | NEEDS_REVIEW | VAGUE_CRITERION, ALLOCATION_UNCLEAR | — |
| SFMC-REQ-017 | ACCEPTABLE | — | — |
| [SFMC-REQ-018](#sfmc-req-018) | NEEDS_REVIEW | VAGUE_CRITERION, UNDEFINED_TERM | — |
| SFMC-REQ-019 | ACCEPTABLE | — | — |
| SFMC-REQ-020 | ACCEPTABLE | — | — |
| [SFMC-REQ-021](#sfmc-req-021) | NEEDS_REVIEW | VAGUE_CRITERION, UNSPECIFIED_RESPONSE, UNDEFINED_TERM | — |
| SFMC-REQ-022 | ACCEPTABLE | — | — |
| SFMC-REQ-023 | ACCEPTABLE | — | — |
| SFMC-REQ-024 | ACCEPTABLE | — | — |
| [SFMC-REQ-025](#sfmc-req-025) | NEEDS_REVIEW | UNDEFINED_TERM, VAGUE_CRITERION | — |
| [SFMC-REQ-026](#sfmc-req-026) | NEEDS_REVIEW | UNDEFINED_TERM, VAGUE_CRITERION | — |
| SFMC-REQ-027 | ACCEPTABLE | — | — |
| SFMC-REQ-028 | ACCEPTABLE | — | — |
| SFMC-REQ-029 | ACCEPTABLE | — | — |
| [SFMC-REQ-030](#sfmc-req-030) | NEEDS_REVIEW | UNDEFINED_TERM, VAGUE_CRITERION | — |
| [SFMC-REQ-031](#sfmc-req-031) | NEEDS_REVIEW | ALLOCATION_UNCLEAR | SWE-184 |
| [SFMC-REQ-032](#sfmc-req-032) | NEEDS_REVIEW | UNDEFINED_TERM, VAGUE_CRITERION | SWE-184 |
| [SFMC-REQ-033](#sfmc-req-033) | NEEDS_REVIEW | UNDEFINED_TERM, VAGUE_CRITERION | SWE-184 |
| [SFMC-REQ-034](#sfmc-req-034) | NEEDS_REVIEW | UNDEFINED_TERM | SWE-184 |
| [SFMC-REQ-035](#sfmc-req-035) | NEEDS_REVIEW | SCOPE_AMBIGUITY, SAFETY_INTERACTION | SWE-184 |
| SFMC-REQ-036 | ACCEPTABLE | — | — |
| [SFMC-REQ-037](#sfmc-req-037) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| [SFMC-REQ-038](#sfmc-req-038) | NEEDS_REVIEW | SCOPE_AMBIGUITY | — |
| SFMC-REQ-039 | ACCEPTABLE | — | — |
| [SFMC-REQ-040](#sfmc-req-040) | NEEDS_REVIEW | UNVERIFIABLE_ABSOLUTE | — |
| [SFMC-REQ-041](#sfmc-req-041) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-042](#sfmc-req-042) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-043](#sfmc-req-043) | NEEDS_REVIEW | ESCAPE_CLAUSE | — |
| SFMC-REQ-044 | ACCEPTABLE | — | — |
| SFMC-REQ-045 | ACCEPTABLE | — | — |
| SFMC-REQ-046 | ACCEPTABLE | — | — |
| [SFMC-REQ-047](#sfmc-req-047) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| [SFMC-REQ-048](#sfmc-req-048) | NEEDS_REVIEW | UNDEFINED_TERM, SCOPE_AMBIGUITY | — |
| [SFMC-REQ-049](#sfmc-req-049) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-050](#sfmc-req-050) | NEEDS_REVIEW | VAGUE_CRITERION | — |
| SFMC-REQ-051 | ACCEPTABLE | — | — |
| [SFMC-REQ-052](#sfmc-req-052) | NEEDS_REVIEW | UNDEFINED_TERM | — |
| [SFMC-REQ-053](#sfmc-req-053) | NEEDS_REVIEW | ALLOCATION_UNCLEAR, UNDEFINED_TERM | — |
| [SFMC-REQ-054](#sfmc-req-054) | NEEDS_REVIEW | OTHER | SWE-184 |

## Requirements needing review

### SFMC-REQ-004

> When the pilot selects a destination, the SFMC shall calculate a safe and efficient route to the destination.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-004 states a valid software obligation, but suffers from quality defects due to the vague term 'efficient' and the undefined domain term 'safe'. Quantitative efficiency criteria and safety constraints must be defined by stakeholders to make the requirement verifiable.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement specifies that the route must be 'efficient' without providing any measurable bounds, metrics, or thresholds (e.g., fuel usage, time of arrival) to evaluate compliance.
- **SRS quotes:**
  - "efficient" (§3.1, SFMC-REQ-004)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define measurable performance and resource criteria for route efficiency, such as maximum time or fuel usage bounds, with stakeholder input.
- **Stakeholder input needed:** Yes

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'safe' is undefined in the requirement, leaving the criteria for hazard avoidance or path constraints unspecified. This defect is acknowledged in §11 Open Item 1.
- **SRS quotes:**
  - "safe" (§3.1, SFMC-REQ-004)
  - "Definition of a safe route." (§11, Open Item 1)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.6](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify explicit rules and constraints for what constitutes a 'safe' route (e.g., minimum clearance distance from hazardous bodies or hostile zones).
- **Stakeholder input needed:** Yes

### SFMC-REQ-005

> When Autopilot mode is enabled, the SFMC shall control the spacecraft propulsion system to follow the selected route.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-005 specifies core software operational behavior for autopilot navigation, but it suffers from scope ambiguity regarding behavior when no route is selected prior to enabling Autopilot mode.

#### Issue 1: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** The requirement specifies behavior when 'Autopilot mode is enabled' to follow 'the selected route', but fails to define the software condition or behavior if Autopilot mode is engaged when no destination or route has been selected.
- **SRS quotes:**
  - "When Autopilot mode is enabled, the SFMC shall control the spacecraft propulsion system to follow the selected route." (§3.1, SFMC-REQ-005)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.5](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the required system response or safety behavior if Autopilot mode is activated without an active, valid route selection.
- **Stakeholder input needed:** Yes

### SFMC-REQ-006

> The autopilot shall deliver the spacecraft reasonably close to the selected destination.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-006 specifies autopilot arrival behavior but uses the vague qualifier 'reasonably close' instead of a measurable distance threshold, making it unverifiable.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The criterion 'reasonably close' is subjective and lacks a measurable bound or target threshold for distance, making the requirement unverifiable through finite testing.
- **SRS quotes:**
  - "reasonably close" (§3.1, SFMC-REQ-006)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.5](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Replace 'reasonably close' with a quantitative positional tolerance threshold (e.g., within X kilometers of the selected destination). Stakeholder input is required to resolve Open Item 2.
- **Stakeholder input needed:** Yes

### SFMC-REQ-007

> The SFMC shall continuously monitor the status of the spacecraft's main engines.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-007 is a valid software requirement, but it uses the vague timing criterion 'continuously monitor' without defining a testable sampling rate or polling interval.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The term 'continuously monitor' lacks a measurable timing bound or frequency (such as a sampling interval or update rate). Because software executes in discrete cycles, an unquantified requirement for 'continuous' monitoring cannot be verified through testing without a specified rate.
- **SRS quotes:**
  - "continuously monitor" (§3.2, SFMC-REQ-007)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.5](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact sampling rate or maximum interval (e.g., at least once every 100 ms) at which the SFMC must poll or process main engine status data.
- **Stakeholder input needed:** Yes

### SFMC-REQ-010

> If the SFMC detects a failure of a main engine, it shall notify the pilot and take appropriate corrective action.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-010 is a valid software requirement, but it is incomplete and unverifiable because it relies on the placeholder phrase 'take appropriate corrective action' to describe fault recovery logic.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement addresses a hazard mitigation function for propulsion failure, but the corrective action criteria remain unresolved.
    - **SRS quotes:**
      - "take appropriate corrective action" (§3.2, SFMC-REQ-010)

#### Issue 1: UNSPECIFIED_RESPONSE

- **Severity:** MAJOR
- **Explanation:** The requirement specifies a trigger (detection of a main engine failure) but uses the placeholder phrase 'take appropriate corrective action' instead of defining the specific software response or recovery logic.
- **SRS quotes:**
  - "take appropriate corrective action" (§3.2, SFMC-REQ-010)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.9](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the specific automated corrective actions the SFMC must execute upon detecting a main engine failure (e.g., thrust rebalancing, fuel cutoff, or transitioning to Emergency mode).
- **Stakeholder input needed:** Yes

### SFMC-REQ-015

> The SFMC shall never permit the pilot to fire a weapon at a friendly spacecraft.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-015 specifies a safety interlock to prevent firing at friendly spacecraft, but it relies on an undefined classification category that is marked as an open item in §11.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement establishes a safety firing inhibit interlock between the software, operator, and weapons hardware, but the rule for identifying friendly targets remains unresolved.
    - **SRS quotes:**
      - "The SFMC shall never permit the pilot to fire a weapon at a friendly spacecraft." (§3.3, SFMC-REQ-015)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement prohibits permitting the pilot to fire at a 'friendly spacecraft', but the criteria used to classify a spacecraft as friendly are undefined and acknowledged as an unresolved open item in the SRS.
- **SRS quotes:**
  - "friendly spacecraft" (§3.3, SFMC-REQ-015)
  - "Criteria for determining whether a detected spacecraft is friendly or hostile." (§11, Open Item 10)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §6.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact criteria, message types, or system inputs (such as IFF responses or fleet status flags) used by the SFMC software to classify a spacecraft as friendly.
- **Stakeholder input needed:** Yes

### SFMC-REQ-016

> The targeting system shall be extremely accurate.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** UNCERTAIN
- **Summary:** SFMC-REQ-016 suffers from major quality defects: it uses the unmeasurable term 'extremely accurate' and ambiguously attributes the obligation to 'the targeting system' rather than the SFMC software.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement relies on the subjective phrase 'extremely accurate' without providing measurable bounds, error tolerances, or quantitative targeting metrics.
- **SRS quotes:**
  - "extremely accurate" (§3.3, SFMC-REQ-016)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.5](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define explicit, measurable targeting accuracy parameters (such as maximum allowable position or angular error) in coordination with project stakeholders, as noted in Section 11 Open Item 7.
- **Stakeholder input needed:** Yes

#### Issue 2: ALLOCATION_UNCLEAR

- **Severity:** MAJOR
- **Explanation:** The requirement assigns the obligation to 'the targeting system' rather than specifying the SFMC software, leaving it unclear whether this requirement applies to the mission computer software or external weapons hardware/subsystems.
- **SRS quotes:**
  - "targeting system" (§3.3, SFMC-REQ-016)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Clarify the target of the requirement to explicitly name the SFMC software and delineate software responsibilities from external targeting hardware.
- **Stakeholder input needed:** Yes

### SFMC-REQ-018

> The SFMC shall clearly indicate which incoming threat represents the greatest danger to the spacecraft.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-018 requires review due to the vague presentation requirement 'clearly indicate' and the undefined term 'greatest danger', both of which render the requirement unverifiable without defined visual parameters and threat ranking criteria.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement specifies that the software shall 'clearly indicate' the threat, which is a subjective criterion that lacks measurable verification parameters or explicit visual interface requirements.
- **SRS quotes:**
  - "clearly indicate" (§3.4, SFMC-REQ-018)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact display mechanism (e.g., highlight in red, flash icon, or position at top of threat list) to make the requirement testable.
- **Stakeholder input needed:** Yes

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'greatest danger' is not defined in the SRS, leaving the algorithm or operational logic for threat ranking unspecified.
- **SRS quotes:**
  - "greatest danger" (§3.4, SFMC-REQ-018)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the objective criteria (e.g., time to impact, target proximity, target classification) used by the SFMC to calculate threat priority.
- **Stakeholder input needed:** Yes

### SFMC-REQ-021

> The SFMC shall respond quickly to dangerous threats.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-021 is a software requirement, but it is unmeasurable and incomplete. It uses the vague term 'quickly', leaves the required software 'respond' action unspecified, and relies on the undefined concept of 'dangerous threats'.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The term 'quickly' is a subjective degree word that provides no measurable bound or timing threshold, rendering the requirement unverifiable.
- **SRS quotes:**
  - "quickly" (§3.4, SFMC-REQ-021)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify an explicit maximum response latency (e.g., within 100 milliseconds) for threat handling.
- **Stakeholder input needed:** Yes

#### Issue 2: UNSPECIFIED_RESPONSE

- **Severity:** MAJOR
- **Explanation:** The requirement states that the software shall 'respond', but fails to specify what concrete action or sequence of operations the SFMC must execute upon detecting a threat.
- **SRS quotes:**
  - "respond" (§3.4, SFMC-REQ-021)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the specific software behaviors required when a threat is detected (e.g., deploying automated countermeasures, alerting the pilot, or initiating evasive maneuvering).
- **Stakeholder input needed:** Yes

#### Issue 3: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement uses the phrase 'dangerous threats' without defining the classification parameters or criteria used to categorize a threat as dangerous.
- **SRS quotes:**
  - "dangerous threats" (§3.4, SFMC-REQ-021)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the threat classification criteria or reference a defined threat evaluation document that identifies which threat conditions trigger this requirement.
- **Stakeholder input needed:** Yes

### SFMC-REQ-025

> All important communications shall be securely encrypted.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-025 is incomplete and unverifiable because it relies on the undefined category 'important communications' and fails to specify an encryption standard or algorithm.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement specifies encryption for 'important communications', but the SRS does not define which communications are classified as important, rendering the applicability scope undefined.
- **SRS quotes:**
  - "important communications" (§3.5, SFMC-REQ-025)
  - "Definition of important communication." (§11, Open Item 4)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the explicit communication types or channels (e.g., all outgoing telemetry, command messages) to which encryption applies.
- **Stakeholder input needed:** Yes

#### Issue 2: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The modifier 'securely encrypted' is non-verifiable because it lacks an objective encryption algorithm, standard, or protocol specification.
- **SRS quotes:**
  - "securely encrypted" (§3.5, SFMC-REQ-025)
  - "Required cybersecurity algorithms and standards." (§11, Open Item 9)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.3.6](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the mandatory cryptographic algorithm or protocol standard (such as AES-256 or TLS 1.3).
- **Stakeholder input needed:** Yes

### SFMC-REQ-026

> The SFMC shall monitor the health of the Navigation, Propulsion, Weapons, Defensive, and Communications systems.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-026 specifies valid software monitoring behavior but needs review because 'health' is an undefined term and no monitoring frequency or quantitative criteria are provided. Routine monitoring functions do not mandate a SWE-184 safety link.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'health' is not defined within the SRS for the Navigation, Propulsion, Weapons, Defensive, or Communications subsystems, leaving developers and testers unable to determine which specific telemetry metrics, status flags, or diagnostics the software is required to evaluate.
- **SRS quotes:**
  - "health" (§3.6, SFMC-REQ-026)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.5](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the specific parameters, status messages, or heartbeat signals that constitute system 'health' for each of the five listed subsystems.
- **Stakeholder input needed:** Yes

#### Issue 2: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement specifies that the software shall 'monitor' subsystem health but omits any measurable execution frequency, polling interval, or sampling rate.
- **SRS quotes:**
  - "monitor the health" (§3.6, SFMC-REQ-026)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.5](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the required monitoring rate or polling cycle (e.g., periodic sampling interval in milliseconds) for monitoring subsystem health.
- **Stakeholder input needed:** Yes

### SFMC-REQ-030

> The SFMC shall immediately notify the pilot of all critical faults.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-030 requires pilot notification of fault conditions, but uses the undefined term 'critical faults' (Open Item 3) and an unmeasurable timing constraint ('immediately').

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'critical faults' is not defined within the SRS, leaving it unclear which fault conditions require this behavior. Section 11 acknowledges this gap as Open Item 3 ('Definition of critical fault').
- **SRS quotes:**
  - "critical faults" (§3.6, SFMC-REQ-030)
  - "Definition of critical fault." (§11, Open Item 3)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.9](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §6.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define a explicit categorization or listing of fault types that constitute critical faults in collaboration with system stakeholders.
- **Stakeholder input needed:** Yes

#### Issue 2: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The timing term 'immediately' lacks a bounded, measurable threshold (such as a maximum response time in milliseconds), rendering the temporal requirement unverifiable by test.
- **SRS quotes:**
  - "immediately" (§3.6, SFMC-REQ-030)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.9](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Replace 'immediately' with an explicit maximum duration threshold (e.g., 'within 250 milliseconds').
- **Stakeholder input needed:** Yes

### SFMC-REQ-031

> The pilot shall be able to place the SFMC into Emergency mode using a dedicated cockpit control.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-031 is a valid software requirement describing an operator-initiated safety transition to Emergency mode, but it is phrased as a pilot capability ('The pilot shall') rather than an explicit software obligation.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement specifies an operator control mechanism to transition the software into Emergency mode (which prioritizes crew survival and recovery), establishing an operator-to-software safety control interface.
    - **SRS quotes:**
      - "place the SFMC into Emergency mode using a dedicated cockpit control" (§4, SFMC-REQ-031)

#### Issue 1: ALLOCATION_UNCLEAR

- **Severity:** MINOR
- **Explanation:** The requirement uses 'The pilot shall' as the subject instead of specifying the obligation on the SFMC software to transition to Emergency mode when the cockpit control signal is received.
- **SRS quotes:**
  - "The pilot shall be able to place the SFMC into Emergency mode" (§4, SFMC-REQ-031)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Rephrase the requirement to state software behavior directly, e.g., 'The SFMC shall transition to Emergency mode upon receiving an activation signal from the dedicated emergency cockpit control.'
- **Stakeholder input needed:** No

### SFMC-REQ-032

> While operating in Emergency mode, the SFMC shall prioritize life-support, navigation, and propulsion functions over nonessential spacecraft functions.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-032 specifies software behavior for Emergency mode, but suffers from undefined terminology ('nonessential spacecraft functions') and a vague criterion ('prioritize'). Stakeholders must define the nonessential functions and technical prioritization mechanisms to make the requirement verifiable.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement specifies a safety control mechanism during Emergency mode to ensure life-support, navigation, and propulsion functions remain available for crew survival and vehicle recovery, but the criteria and scope for shedding nonessential functions remain unresolved.
    - **SRS quotes:**
      - "prioritize life-support, navigation, and propulsion functions over nonessential spacecraft functions." (§4, SFMC-REQ-032)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The term 'nonessential spacecraft functions' relies on a functional category that is never defined in the SRS, leaving implementation and verification teams without objective boundaries for what software functions to shed or suppress.
- **SRS quotes:**
  - "nonessential spacecraft functions" (§4, SFMC-REQ-032)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Explicitly define which spacecraft subsystems and software tasks are categorized as nonessential during Emergency mode operations.
- **Stakeholder input needed:** Yes

#### Issue 2: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement specifies that the software shall 'prioritize' certain functions without defining the required software mechanism or performance threshold (e.g., task preemption, CPU resource allocation limits, network bandwidth throttling, or disabling nonessential interfaces).
- **SRS quotes:**
  - "prioritize" (§4, SFMC-REQ-032)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact software implementation logic for prioritization, such as suspending nonessential task execution or allocating deterministic CPU cycles and interface bandwidth to critical functions.
- **Stakeholder input needed:** Yes

### SFMC-REQ-033

> If the spacecraft is seriously damaged, the SFMC shall automatically determine the safest destination.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-033 defines an automated emergency response software feature, but relies on the undefined trigger condition 'seriously damaged' and the vague criterion 'safest destination'. Stakeholder input is required to define quantifiable damage thresholds and destination evaluation logic.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): SFMC-REQ-033 specifies a software safety mitigation mechanism triggered by vehicle damage, but the parameters for identifying damage and selecting a safe destination are left incomplete.
    - **SRS quotes:**
      - "automatically determine the safest destination" (§4, SFMC-REQ-033)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The condition 'seriously damaged' is not defined in the SRS, leaving the trigger criteria for this emergency function ambiguous and unverifiable.
- **SRS quotes:**
  - "seriously damaged" (§4, SFMC-REQ-033)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify explicit operational conditions or fault thresholds (such as loss of hull integrity percentage or failure of specific critical propulsion components) that constitute serious damage.
- **Stakeholder input needed:** Yes

#### Issue 2: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement uses the superlative 'safest destination' without providing measurable criteria or priority logic to evaluate destination safety.
- **SRS quotes:**
  - "safest destination" (§4, SFMC-REQ-033)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define explicit criteria for destination safety ranking, such as proximity, available fuel vs. required delta-v, and presence of friendly forces or landing facilities.
- **Stakeholder input needed:** Yes

### SFMC-REQ-034

> The SFMC shall be capable of automatically flying the spacecraft to a safe location during an emergency.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-034 specifies an emergency safety function but relies on the undefined term 'safe location', making the software capability unverifiable until stakeholders establish objective destination selection criteria.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): The requirement specifies a safety mitigation function (automatically piloting the spacecraft to a safe location to protect the vehicle and crew during an emergency), but its target criteria remain unresolved.
    - **SRS quotes:**
      - "automatically flying the spacecraft to a safe location during an emergency" (§4, SFMC-REQ-034)

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement relies on 'safe location', which is not defined anywhere in the SRS, leaving the automated flight objective unverifiable and forcing design assumptions.
- **SRS quotes:**
  - "safe location" (§4, SFMC-REQ-034)
  - "Definition of a safe location during an emergency." (§11, Open Item 5)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the precise criteria, coordinates, or deterministic decision rules the SFMC software must use to select a safe location during emergency operations.
- **Stakeholder input needed:** Yes

### SFMC-REQ-035

> The pilot shall always be able to override automatic spacecraft controls.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-035 defines a pilot safety override function, but is incomplete. It suffers from scope ambiguity regarding which automatic controls can be overridden and lacks explicit safety interaction criteria such as precedence and input validation mechanics.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): SFMC-REQ-035 states an operator safety control (allowing human manual override of automated spacecraft control software), but leaves the specific control criteria, safety preconditions, and precedence undefined.
    - **SRS quotes:**
      - "override automatic spacecraft controls" (§4, SFMC-REQ-035)

#### Issue 1: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** The term 'automatic spacecraft controls' is ambiguous because the SRS does not specify which automated functions or operational modes (e.g., Autopilot in SFMC-REQ-005, Emergency Autopilot in SFMC-REQ-034, Automatic Countermeasures in SFMC-REQ-020) are subject to pilot override.
- **SRS quotes:**
  - "automatic spacecraft controls" (§4, SFMC-REQ-035)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Explicitly identify all automated functions, control loops, and operational modes that the pilot can override.
- **Stakeholder input needed:** Yes

#### Issue 2: SAFETY_INTERACTION

- **Severity:** MAJOR
- **Explanation:** The requirement states the pilot must 'always be able to override' automated controls, but fails to define the safety precedence, input mechanism, or constraints (such as requiring two independent pilot actions to prevent inadvertent override during critical automated maneuvers).
- **SRS quotes:**
  - "always be able to override" (§4, SFMC-REQ-035)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.4](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the precise pilot actions required to perform an override, precedence logic between manual inputs and automatic controls, and any safety constraints on override execution.
- **Stakeholder input needed:** Yes

### SFMC-REQ-037

> The SFMC shall respond to pilot commands without noticeable delay.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-037 uses the subjective phrase 'without noticeable delay' to specify response timing. This vague criterion prevents verification by test and requires stakeholder input to establish a quantitative latency limit.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The phrase 'without noticeable delay' is subjective and not measurable. A test cannot conclusively establish compliance without a defined quantitative response time limit (such as a maximum allowable latency in milliseconds).
- **SRS quotes:**
  - "without noticeable delay" (§5, SFMC-REQ-037)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Replace 'without noticeable delay' with a specific maximum response time limit (e.g., 'within 100 milliseconds'), taking into account §11 Open Item 8.
- **Stakeholder input needed:** Yes

### SFMC-REQ-038

> During normal operation, the SFMC shall update flight information displayed to the pilot at least 10 times per second.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-038 specifies a clear performance requirement for display update frequency (10 times per second), but uses the phrase 'normal operation' which is ambiguous given the specific operational modes defined in SRS §1.3.

#### Issue 1: SCOPE_AMBIGUITY

- **Severity:** MINOR
- **Explanation:** The phrase 'normal operation' is used to scope the requirement, but SRS §1.3 defines operational modes as Standby, Manual Flight, Autopilot, Combat, and Emergency. It is unclear whether 'normal operation' applies to all non-emergency modes or a specific subset of modes.
- **SRS quotes:**
  - "normal operation" (§5, SFMC-REQ-038)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.2](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Replace 'normal operation' with explicit operational modes (such as Manual Flight, Autopilot, and Combat) defined in SRS §1.3.
- **Stakeholder input needed:** Yes

### SFMC-REQ-040

> The SFMC software shall never crash during a mission.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-040 contains a writing defect because 'shall never crash' is an unverifiable absolute claim that cannot be verified by finite testing. Stakeholders should define concrete, verifiable reliability metrics or crash recovery behaviors instead.

#### Issue 1: UNVERIFIABLE_ABSOLUTE

- **Severity:** MAJOR
- **Explanation:** The phrase 'shall never crash' constitutes an absolute universal statement across unbounded operational inputs and execution scenarios. Finite testing cannot verify that a crash will never occur under any circumstance.
- **SRS quotes:**
  - "shall never crash" (§6, SFMC-REQ-040)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Stakeholders should replace this absolute statement with verifiable reliability, availability, or fault-handling metrics, such as a specified Mean Time Between Failures (MTBF) or explicit fault-recovery requirements.
- **Stakeholder input needed:** Yes

### SFMC-REQ-041

> If a recoverable software fault occurs, the SFMC shall recover automatically without requiring pilot intervention.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-041 requires automatic fault recovery for software, but relies on the undefined term 'recoverable software fault' without specifying fault categories or concrete recovery mechanisms.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement conditions behavior on a 'recoverable software fault', but the SRS provides no definition, categorization, or criteria to distinguish software faults that are recoverable from those that are not, rendering test verification ambiguous.
- **SRS quotes:**
  - "recoverable software fault" (§6, SFMC-REQ-041)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.9](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §6.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact types of software faults (e.g., process crashes, execution timeouts, memory exceptions) that require automatic recovery, along with the required recovery mechanism (e.g., module restart, fallback state, or checkpoint restore).
- **Stakeholder input needed:** Yes

### SFMC-REQ-042

> Recovery from a software fault shall not cause the loss of important mission data.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-042 specifies an obligation on the software during fault recovery, but relies on the undefined term 'important mission data'. Stakeholders must define which data sets require persistence during fault recovery to make the requirement implementable and testable.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement relies on the term 'important mission data', but the SRS does not define which data categories or specific state/log items are considered 'important'. Without defining what data must be retained, implementation cannot guarantee proper persistence, and verification cannot test for data loss.
- **SRS quotes:**
  - "important mission data" (§6, SFMC-REQ-042)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §6.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the explicit data types, parameters, or logs (e.g., mission log, current navigation state, vehicle fault history) that must be preserved during fault recovery.
- **Stakeholder input needed:** Yes

### SFMC-REQ-043

> If a spacecraft subsystem becomes unavailable, the SFMC shall continue operating using the remaining available systems whenever possible.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-043 contains an escape clause ('whenever possible') that makes degraded operation behavior undefined and unverifiable. Specific degraded modes and failure responses must be defined with stakeholder input.

#### Issue 1: ESCAPE_CLAUSE

- **Severity:** MAJOR
- **Explanation:** The qualifier 'whenever possible' excuses non-compliance and makes the requirement unverifiable, as it does not define specific conditions, degraded modes, or boundaries under which the software is obligated to maintain operation.
- **SRS quotes:**
  - "whenever possible" (§6, SFMC-REQ-043)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §6.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Remove the escape clause and specify explicit degraded operating modes and capabilities for each subsystem failure scenario.
- **Stakeholder input needed:** Yes

### SFMC-REQ-047

> The mission log shall contain sufficient storage for an entire mission.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-047 is an unquantified data storage requirement because 'sufficient storage' is non-measurable. Specific log capacity metrics or sizing constraints must be defined.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The requirement specifies 'sufficient storage' without defining a quantifiable capacity (e.g., megabytes, gigabytes, or maximum number of log entries), making it unverifiable during testing.
- **SRS quotes:**
  - "sufficient storage" (§7, SFMC-REQ-047)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.3](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §6.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact data storage size (or entry capacity) needed to accommodate event logging over the maximum defined mission duration.
- **Stakeholder input needed:** Yes

### SFMC-REQ-048

> The SFMC shall verify that the pilot is authorized before enabling spacecraft operation.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-048 requires pilot verification prior to enabling operation, but fails to define the criteria or mechanisms for verifying that a pilot is 'authorized' and leaves the scope of 'spacecraft operation' ambiguous.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement states that the SFMC must verify that the pilot is 'authorized', but the SRS does not define the criteria, credentials, or mechanism (e.g., biometrics, passcode, security token) used to verify pilot authorization.
- **SRS quotes:**
  - "authorized" (§8, SFMC-REQ-048)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the specific authentication mechanisms, credential formats, and authorization criteria required for pilot verification.
- **Stakeholder input needed:** Yes

#### Issue 2: SCOPE_AMBIGUITY

- **Severity:** MAJOR
- **Explanation:** The phrase 'spacecraft operation' is ambiguous regarding which subsystems, modes, or flight controls are inhibited prior to pilot verification versus which basic functions (e.g., telemetry monitoring or standby diagnostics) remain accessible.
- **SRS quotes:**
  - "spacecraft operation" (§8, SFMC-REQ-048)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Explicitly identify the scope of spacecraft operations and functions that are disabled until pilot authorization is established.
- **Stakeholder input needed:** Yes

### SFMC-REQ-049

> The SFMC shall reject unauthorized commands received through the spacecraft communications system.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-049 correctly defines a software behavioral requirement, but it contains a MAJOR UNDEFINED_TERM issue because 'unauthorized commands' lacks defined criteria or authentication rules for determining command validity.

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement relies on the term 'unauthorized commands' without defining the security criteria, authentication protocols, or access control rules used to identify whether an incoming command is authorized or unauthorized.
- **SRS quotes:**
  - "unauthorized commands" (§8, SFMC-REQ-049)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.7](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.3.6](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact authentication and validation mechanisms (e.g., cryptographic signature verification, authorization tokens, or origin validation) used to determine command authorization, as well as the required response when an unauthorized command is detected (e.g., logging, alerting, or dropping the packet).
- **Stakeholder input needed:** Yes

### SFMC-REQ-050

> The SFMC shall use state-of-the-art security techniques to protect the spacecraft from cyberattack.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-050 is a software requirement but suffers from major vagueness due to the phrase 'state-of-the-art security techniques'. Specific security protocols and standards must be defined before the requirement can be verified.

#### Issue 1: VAGUE_CRITERION

- **Severity:** MAJOR
- **Explanation:** The phrase 'state-of-the-art security techniques' is subjective and provides no quantifiable bounds, specific security standards, or defined algorithms to enable verification.
- **SRS quotes:**
  - "state-of-the-art security techniques" (§8, SFMC-REQ-050)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify exact cybersecurity standards, authentication protocols, and cryptographic algorithms (e.g., AES-256 encryption, TLS 1.3) required for implementation and verification.
- **Stakeholder input needed:** Yes

### SFMC-REQ-052

> The SFMC shall communicate with spacecraft subsystems using the Starhawk spacecraft data network.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-052 is a valid software requirement but needs review because it specifies communication over the 'Starhawk spacecraft data network' without defining the network protocols, message formats, or referencing an Interface Control Document (ICD).

#### Issue 1: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement mandates communication over the 'Starhawk spacecraft data network', but this network interface, its protocols, message formats, and data rates are left undefined in the SRS, and no Interface Control Document (ICD) is referenced.
- **SRS quotes:**
  - "Starhawk spacecraft data network" (§9, SFMC-REQ-052)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.3.6](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the exact communication protocols, data formats, and standards to be used on the Starhawk spacecraft data network, or reference the applicable Interface Control Document (ICD) or Interface Design Description (IDD).
- **Stakeholder input needed:** Yes

### SFMC-REQ-053

> Authorized maintenance personnel shall be able to install updated SFMC software while the spacecraft is in Standby mode.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-053 requires review because it frames the requirement around human personnel rather than software functionality and relies on an undefined maintenance user authorization concept.

#### Issue 1: ALLOCATION_UNCLEAR

- **Severity:** MAJOR
- **Explanation:** The requirement is phrased around the capability of human personnel ('Authorized maintenance personnel shall be able to') rather than specifying the obligation of the SFMC software to provide an update interface or accept software installations under specified conditions.
- **SRS quotes:**
  - "Authorized maintenance personnel shall be able to install updated SFMC software" (§9, SFMC-REQ-053)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Rephrase the requirement with the SFMC software as the subject, for example: 'The SFMC shall provide a software update function that allows authenticated maintenance personnel to install software updates while in Standby mode.'
- **Stakeholder input needed:** No

#### Issue 2: UNDEFINED_TERM

- **Severity:** MAJOR
- **Explanation:** The requirement references 'Authorized maintenance personnel', but the SRS does not define maintenance personnel user classes, authorization levels, or authentication mechanisms (unlike pilot authorization in SFMC-REQ-048).
- **SRS quotes:**
  - "Authorized maintenance personnel" (§9, SFMC-REQ-053)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.1.3](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Define the maintenance user class and specify the credentials or authorization protocol required to perform software updates.
- **Stakeholder input needed:** Yes

### SFMC-REQ-054

> The SFMC shall verify the integrity and authenticity of a software update before installing it.

- **Quality status:** NEEDS_REVIEW
- **Software requirement status:** YES
- **Summary:** SFMC-REQ-054 requires the SFMC to verify update integrity and authenticity prior to installation, serving as a key security and safety gate. However, it lacks specific cryptographic verification standards and explicit failure-handling behavior, leaving the requirement incomplete pending resolution of Open Item 9.
- **SWE links:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT (strength: PARTIAL_CONTENT): Verifying update integrity and authenticity acts as a software safety control to prevent loading corrupted or unauthorized software onto the spacecraft flight computer. However, the requirement is partial because the specific verification criteria and failure response behaviors are not fully specified.
    - **SRS quotes:**
      - "verify the integrity and authenticity of a software update before installing it" (§9, SFMC-REQ-054)

#### Issue 1: OTHER

- **Severity:** MAJOR
- **Explanation:** The requirement mandates verifying the integrity and authenticity of software updates prior to installation, but fails to specify the required verification mechanisms, cryptographic algorithms, or acceptance standards. Furthermore, it omits explicit error-handling and rejection behavior when verification fails. Section 11, Open Item 9 explicitly acknowledges that required cybersecurity algorithms and standards are currently unresolved.
- **SRS quotes:**
  - "verify the integrity and authenticity of a software update before installing it" (§9, SFMC-REQ-054)
  - "Required cybersecurity algorithms and standards." (§11, Open Item 9)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §7.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Specify the cryptographic standard and algorithms (e.g., digital signatures, cryptographic hashes) required for authenticity and integrity verification, and explicitly define the software rejection and logging response if verification fails once stakeholders resolve Open Item 9.
- **Stakeholder input needed:** Yes

## Relationships

### REL-001: SAFETY_INTERACTION

- **Requirements:** SFMC-REQ-015, SFMC-REQ-035
- **Status:** NEEDS_CLARIFICATION
- **Explanation:** There is a potential scope overlap and interaction regarding whether pilot override can bypass software safety inhibits. SFMC-REQ-015 restricts weapon firing unconditionally, while SFMC-REQ-035 grants universal pilot override authority over automatic controls without defining if safety inhibits are included.
- **SRS quotes:**
  - "The SFMC shall never permit the pilot to fire a weapon at a friendly spacecraft." (§3.3, SFMC-REQ-015)
  - "The pilot shall always be able to override automatic spacecraft controls." (§4, SFMC-REQ-035)
- **NASA references:**
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
  - [NPR-7150.2D §4.1.6 (SWE-054)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
- **Recommendation:** Clarify SFMC-REQ-035 to explicitly bound pilot override to flight navigation controls and specify that safety inhibits, such as friendly fire blocks, cannot be overridden.

### REL-002: NONE

- **Requirements:** SFMC-REQ-002, SFMC-REQ-038
- **Status:** NO_CONFIRMED_CONFLICT
- **Explanation:** Different numeric minimums are not a conflict because updating displayed flight information at 10 Hz (every 100 milliseconds) fulfills both the general display update constraint and the 500 millisecond position display requirement.
- **SRS quotes:**
  - "The SFMC shall update the displayed spacecraft position at least once every 500 milliseconds" (§3.1, SFMC-REQ-002)
  - "the SFMC shall update flight information displayed to the pilot at least 10 times per second." (§5, SFMC-REQ-038)
- **NASA references:**
  - [NPR-7150.2D §4.1.6 (SWE-054)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
  - [NASA-HDBK-2203-5.09 §3.2.2.1](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** No requirement change is needed to resolve a conflict. Optionally, harmonize display timing references across sections for clarity.

### REL-003: NONE

- **Requirements:** SFMC-REQ-033, SFMC-REQ-034
- **Status:** NO_CONFIRMED_CONFLICT
- **Explanation:** The requirements work together without contradiction: SFMC-REQ-033 provides the destination selection logic, while SFMC-REQ-034 provides the automated piloting capability to execute transit to that location.
- **SRS quotes:**
  - "the SFMC shall automatically determine the safest destination." (§4, SFMC-REQ-033)
  - "The SFMC shall be capable of automatically flying the spacecraft to a safe location during an emergency." (§4, SFMC-REQ-034)
- **NASA references:**
  - [NPR-7150.2D §4.1.6 (SWE-054)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
  - [NASA-HDBK-2203-5.09 §3.2.1.5](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Maintain both requirements as complementary elements of Emergency mode functionality.

## Document findings

### DOC-001: TRACEABILITY

- **Status:** PARTIAL
- **Issue code:** INCOMPLETE_TRACEABILITY
- **Searched scope:** SRS §10
- **Explanation:** Section 10 identifies high-level mission needs but lacks mapping between the software requirements and these parent needs.
- **SRS quotes:**
  - "A complete requirement-to-mission-need traceability matrix has not yet been developed." (§10)
- **NASA references:**
  - [NPR-7150.2D §3.12.1 (SWE-052)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter3) — NPR_REQUIREMENT
  - [NASA-HDBK-2203-5.09 §3.8](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Develop and include a complete bidirectional requirement-to-mission-need traceability matrix linking each software requirement to its parent mission need.

### DOC-002: QUALIFICATION_PROVISIONS

- **Status:** MISSING
- **Issue code:** MISSING_QUALIFICATION_PROVISIONS
- **Searched scope:** FULL
- **Explanation:** The SRS contains no section specifying qualification provisions or verification methods for the defined software requirements.
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.c](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NASA-HDBK-2203-5.09 §3.3](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Add a Qualification Provisions section specifying the verification method (testing, analysis, inspection, or demonstration) for each software requirement.

### DOC-003: ACCEPTANCE_CRITERIA

- **Status:** PARTIAL
- **Issue code:** MISSING_ACCEPTANCE_CRITERIA
- **Searched scope:** SRS §§3–9
- **Explanation:** Several requirement statements rely on ambiguous, non-measurable language instead of quantitative acceptance criteria.
- **SRS quotes:**
  - "reasonably close" (§3.1, SFMC-REQ-006)
  - "extremely accurate" (§3.3, SFMC-REQ-016)
  - "without noticeable delay" (§5, SFMC-REQ-037)
- **NASA references:**
  - [NPR-7150.2D §4.1.2 (SWE-050)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
  - [NASA-HDBK-2203-5.09 §3.7](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
- **Recommendation:** Replace subjective terms with clear, quantitative, and testable acceptance criteria across requirements in sections 3 through 9.

### DOC-004: REQUIREMENT_IDENTIFIERS

- **Status:** PARTIAL
- **Issue code:** UNNUMBERED_REQUIREMENTS
- **Searched scope:** SRS §2.1
- **Explanation:** Section 2.1 includes normative requirements containing 'shall' that lack requirement tags/identifiers.
- **SRS quotes:**
  - "The SFMC shall receive pilot commands from the cockpit controls." (§2.1)
  - "The SFMC shall display spacecraft status information on the pilot's primary display." (§2.1)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §1.b](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NPR-7150.2D §4.1.2 (SWE-050)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
- **Recommendation:** Assign unique requirement identifiers to all normative 'shall' statements in section 2.1 or rephrase them as non-normative context.

### DOC-005: SAFETY_DEFINITIONS

- **Status:** PARTIAL
- **Issue code:** INCOMPLETE_SAFETY_DEFINITIONS
- **Searched scope:** SRS §§3.3,4,11
- **Explanation:** Key terms governing safety-critical functions (e.g., friendly spacecraft target interlocks and emergency safe locations) are not defined in the requirements and are documented as open items.
- **SRS quotes:**
  - "friendly spacecraft" (§3.3, SFMC-REQ-015)
  - "Definition of a safe location during an emergency." (§11, Open Item 5)
  - "Criteria for determining whether a detected spacecraft is friendly or hostile." (§11, Open Item 10)
- **NASA references:**
  - [NASA-HDBK-2203-5.09 §3.2.1.4](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695669/5.09+-+SRS+-+Software+Requirements+Specification) — HANDBOOK_GUIDANCE
  - [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
- **Recommendation:** Resolve open items to explicitly define safety-critical terms and logic relied upon by safety requirements.

## SWE coverage

### SWE-050

- **Document evidence:** PARTIAL_EVIDENCE
- **Project compliance:** NOT_DETERMINED
- **Rationale:** Software requirements are established and recorded within the SRS document. However, requirements for COTS, GOTS, MOTS, OSS, or reused software components are completely absent, and formal approval/maintenance records reside outside the document.
- **SRS quotes:**
  - "This Software Requirements Specification defines the software requirements for the Starhawk Space Fighter Mission Computer (SFMC)." (§1.1, Purpose)
- **External evidence needed:**
  - Software Development Plan (SDP)
  - Software Configuration Management Plan
  - Change Control Board (CCB) approval records and signature sheets
  - COTS/GOTS/MOTS/OSS trade studies and software reuse evaluation records
- **NASA reference:** [NPR-7150.2D §4.1.2 (SWE-050)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT

### SWE-051

- **Document evidence:** PARTIAL_EVIDENCE
- **Project compliance:** NOT_DETERMINED
- **Rationale:** High-level mission needs are mapped in Section 10, but the document explicitly states that a complete requirement-to-mission-need traceability matrix has not yet been developed and leaves key parameters unresolved in Section 11.
- **SRS quotes:**
  - "A complete requirement-to-mission-need traceability matrix has not yet been developed." (§10, Requirement Traceability)
- **External evidence needed:**
  - Top-level Systems Engineering Requirements Specification
  - System and Software Safety Analysis Reports (e.g., Hazard Analysis)
  - Hardware Interface Control Documents (ICDs) and Specifications
  - Software Requirements Analysis and Trade Study reports
- **NASA reference:** [NPR-7150.2D §4.1.3 (SWE-051)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT

### SWE-184

- **Document evidence:** DOCUMENTED
- **Project compliance:** NOT_DETERMINED
- **Rationale:** Software-related safety constraints and controls are explicitly documented in the SRS, including restrictions on firing at friendly spacecraft, automated threat countermeasures, and pilot command override capabilities.
- **Supported by requirements:** SFMC-REQ-015, SFMC-REQ-035
- **SRS quotes:**
  - "The SFMC shall never permit the pilot to fire a weapon at a friendly spacecraft." (§3.3, SFMC-REQ-015)
  - "The pilot shall always be able to override automatic spacecraft controls." (§4, SFMC-REQ-035)
- **External evidence needed:**
  - System Hazard Analysis (SHA) and System Safety Plan
  - Software System Safety Technical Report
  - Hazard Tracking System logs showing hazard mitigation mapping to SRS requirements
- **NASA reference:** [NPR-7150.2D §4.1.4 (SWE-184)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT

### SWE-053

- **Document evidence:** NOT_ASSESSABLE
- **Project compliance:** NOT_DETERMINED
- **Rationale:** The requirement mandates a management process for tracking and managing changes over time, which cannot be assessed from the contents of the SRS itself.
- **External evidence needed:**
  - Software Configuration Management Plan
  - Change Control Board (CCB) meeting minutes
  - Software Change Requests (SCRs) and Change Request tracking repository
  - Version control repository commit logs and baseline history
- **NASA reference:** [NPR-7150.2D §4.1.5 (SWE-053)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT

### SWE-054

- **Document evidence:** NOT_ASSESSABLE
- **Project compliance:** NOT_DETERMINED
- **Rationale:** Tracking inconsistencies among requirements, plans, and products to closure is a management process. The SRS lists unresolved items but cannot demonstrate process closure.
- **SRS quotes:**
  - "The following items remain to be resolved during development:" (§11, Open Items)
- **External evidence needed:**
  - Corrective Action Tracking System / Discrepancy Reports
  - Software Quality Assurance (SQA) audit reports and inconsistency logs
  - Requirements Verification Matrix
  - CCB action item logs and closure records
- **NASA reference:** [NPR-7150.2D §4.1.6 (SWE-054)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT

### SWE-055

- **Document evidence:** NOT_ASSESSABLE
- **Project compliance:** NOT_DETERMINED
- **Rationale:** Requirements validation is a project process involving customer reviews, simulations, or operational evaluations that cannot be proven by the static text of an SRS.
- **External evidence needed:**
  - Software Validation Plan
  - Requirements Validation Review (RVR) reports and stakeholder sign-offs
  - Operational Concept Document (OpsCon) validation feedback
  - User-in-the-loop simulation and prototype test reports
- **NASA reference:** [NPR-7150.2D §4.1.7 (SWE-055)](https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7150_002D_&page_name=Chapter4) — NPR_REQUIREMENT
