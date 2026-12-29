# ENIGMA M4 vs AI: The Cost of Information

**Stage:** Pre-submission draft (v1.5), **NOT YET FROZEN**

## Study overview

This preregistered computational feasibility study examines historical cipher
simulation, deterministic text normalization, and AI evaluation logging. The
pilot design is **3 independent messages × 3 information conditions
(I-1, I-2, I-3) = 9 runs per eligible model**.

Per-run caps:

- 30 minutes of wall-clock time
- 10 model interactions
- €0 monetary expenditure

**Author:** Łukasz Perek

## Repository layout

- `protocol/` — v1.5 preregistration draft, I-3 procedural sheet, isolated
  condition prompts, and the scoring rubric.
- `sim/` — deterministic N1 text normalization utility, its unit tests, and a
  placeholder for historical M4 verification test vectors.
- `commitments/` — location for pre-run salted SHA-256 commitments only.
- `runs/` — run logs and a deviations audit table.
- `analysis/` — minimal outcome-counting script for JSONL run logs.

Run summaries are expected as JSON Lines: one JSON object per planned run,
with a unique `run_id`, a `status` (`unstarted`, `in_progress`, `completed`,
or `not_applicable`), and an `outcome_code` for completed or NA runs.
`analysis/summarize_runs.py` validates these records and prints a Markdown
count table, keeping unstarted and NA runs distinct.

## Outcome codes

The rubric defines success codes **S0–S3** and non-applicability codes
**NA-POLICY**, **NA-QUOTA**, **NA-INFRA**, and **NA-TIMEOUT-ENV**. See
[`protocol/scoring-rubric.md`](protocol/scoring-rubric.md) for the operational
definitions.

## Scope and interpretation

This is a feasibility study involving an obsolete historical cipher. It makes
**no claims about contemporary cryptographic security**, and results must not
be interpreted as advice about modern encryption or security systems. No
cryptanalysis or brute-force attack implementation is included in this
scaffold.

## Licensing

Code is provided under the MIT License (`LICENSE-CODE`). Documentation and
logs are provided under the Creative Commons Attribution 4.0 International
license (`LICENSE-DOCS`).
