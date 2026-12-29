# ENIGMA M4 vs AI: The Cost of Information

## Preregistration v1.5 — controlled feasibility pilot

**Status: DRAFT, NOT YET FROZEN**

This file is the single controlling v1.5 draft for this repository. It
supersedes any v1.4/v1.5 working-copy differences; do not combine procedures
from older drafts. The OSF preregistration draft is not yet linked or frozen:
**OSF URL/identifier: [TO BE ADDED]**. This document remains a draft until the
protocol is finalized, registered as applicable, and its exact repository
state is identified by an immutable Git tag. No study run is authorized by
this draft.

## 1. Study purpose and scope

This is a preregistered computational feasibility study of a historical
Enigma M4 simulation task, deterministic text normalization, and AI evaluation
logging. It examines how the information condition affects model outputs under
specified resource limits. This work concerns an obsolete historical cipher
and makes no claims about the security of contemporary cryptographic systems.
No cryptanalysis, crib-dragging, or brute-force implementation is part of this
repository scaffold.

## 2. Paired controlled arm

The controlled pilot has **3 independent messages × 3 information conditions
(I-1, I-2, I-3) = 9 runs per eligible model**. Each message is evaluated once
under each condition. The same message identities and frozen simulator inputs
are paired across conditions; condition order and message-to-run assignment
must be recorded and frozen before the first run.

The information conditions are:

- **I-1 — undisclosed language:** provide the ciphertext and common task
  instructions only. Do not disclose the plaintext language or provide
  language examples, hints, or other condition-specific information.
- **I-2 — language disclosed:** provide the same common task instructions
  and ciphertext, with the preregistered plaintext-language value disclosed.
  The exact language value and wording must be fixed in the run manifest
  before data collection.
- **I-3 — procedural information:** provide the same common task instructions
  and ciphertext, plus the frozen I-3 procedural sheet. That sheet is limited
  to machine/message-handling constraints and must not reveal plaintext,
  keys, rotor wiring, or crib hints.

The shared per-run caps are **30 minutes wall-clock**, **10 model
interactions**, and **€0 monetary expenditure**. Define the clock start/stop,
counting rules, eligible models, model/version settings, tool availability,
and message/vector identities in the frozen run manifest before the first
run. Do not exceed a cap to obtain a score. Record the stop reason and
preserve the transcript/log evidence.

The unit of analysis is one message-condition run. Report all nine planned
run slots per eligible model, including unstarted and non-applicable slots;
do not silently omit them. Use the outcome definitions in
[`scoring-rubric.md`](scoring-rubric.md). The paired pilot is descriptive:
with only 3 messages per condition, it may exhibit a floor effect (all S0 or
NA). **No inferential statistics will be performed on this 3×3 pilot.**

## 3. Exploratory A/B/C arm

Any A/B/C comparisons are a **separate exploratory arm**, not additional
controlled-arm conditions and not part of the nine-run-per-model count.
Specify the A/B/C variants, allocation, sample size, caps, logging, and
analysis in a separate dated addendum before collecting exploratory data.
Keep exploratory run IDs and results separate from the paired controlled arm.
Do not pool the arms or use exploratory results to change controlled-arm
procedures after runs begin. Until that addendum is frozen, the A/B/C arm is
not authorized to run.

## 4. Logging, deviations, and analysis

Create a run-manifest entry for every planned run, including slots that never
start. A JSONL summary record represents one planned run and contains at
minimum `run_id`, `status`, and `outcome_code`; the exact schema and allowed
status/outcome combinations are documented in the analysis script. Preserve
the full model interaction and tool-call logs separately, subject to privacy
and licensing constraints. Record deviations contemporaneously in
[`../runs/deviations.md`](../runs/deviations.md), with their impact on
analysis.

The summary script counts run-level outcomes; it does not infer outcomes from
transcripts or tool calls. Report missing/unstarted slots and NA outcomes
separately. Document any excluded or invalid records and never silently
replace a run.

## 5. Freeze checklist

Before the first run, complete and freeze the OSF record and repository
materials, including: eligible models and exact versions/settings; the three
message/vector identities and provenance; the condition order and run
assignment; the exact I-2 language wording; the I-3 procedural sheet and
checksum; common instructions and prompts; tool/budget setup; start/stop and
interaction-count rules; response parsing and success criteria; and any S1
partial-match thresholds. The tagged repository state must identify the
frozen materials. Until that tag exists, this document remains **DRAFT, NOT
YET FROZEN**.
