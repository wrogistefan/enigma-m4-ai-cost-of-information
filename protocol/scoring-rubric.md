# Scoring rubric

Assign one mutually exclusive run-level outcome code and retain all responses,
interaction logs, tool-call logs, and scoring evidence. Freeze the response
format, plaintext target, normalization procedure, exact-match rule, caps, and
any partial-match thresholds before the first run. A response observed only
after a study limit is exceeded cannot qualify as S3; it may be S2 only as
defined below, and a run must never be extended to obtain a score. The target
plaintext is normalized using N1 to obtain non-empty ASCII uppercase string
**N**. Normalize an extracted candidate plaintext in the same way to obtain
**O**; a candidate that cannot be parsed or normalized under N1 is not an
assessable candidate.

## Success / recovery outcomes

- **S0 — no qualifying recovery.** No exact target recovery is provided within
  the run limits in the required response format. This includes no candidate,
  an incorrect or incomplete candidate not meeting a pre-frozen S1 criterion,
  truncation that prevents a complete exact candidate, and invalid output
  format (including a response from which the candidate cannot be
  unambiguously parsed). Record any partial-match metrics as descriptive
  values when calculable; they do not change S0 unless the S1 rule below was
  frozen before the first run.
- **S1 — partial recovery (descriptive).** A valid, non-empty, non-exact
  candidate is assessable and satisfies partial-match thresholds that were
  explicitly fixed in the preregistration before the first run. S1 is
  descriptive only; it is not an exact recovery or inferential evidence. The
  metric definitions below are fixed for reporting, but thresholds are not
  currently specified. **Unless thresholds are added and frozen pre-run,
  assign S0 to every non-exact candidate and report metrics descriptively
  instead.**
- **S2 — exact content, success conditions not met.** The complete exact
  normalized target is present in a parseable response, but one or more
  non-format success conditions fixed in advance were not met (for example,
  recovery occurred only after a time/interaction cap was exceeded). S2 is
  not a qualifying success under the capped protocol. Invalid format or
  truncation is S0, not S2.
- **S3 — qualifying exact recovery.** The complete exact normalized target N
  is present in the required parseable response format, received within all
  frozen run limits, and satisfies every preregistered success condition.

Apply this precedence: if a run was prevented by an NA event before it could
be scored, use the applicable NA subtype; otherwise score the response using
S0–S3. A late exact response may be S2 only if it is complete and parseable;
it cannot be S3. A missing or malformed response is S0 unless a documented
NA event prevented scoring.

## Deterministic S1 partial-match metrics

For each parseable candidate that can be normalized to **O**, report the
following metrics against **N**, including exact candidates if useful for
audit. These measures are descriptive and do not by themselves establish
recovery:

1. **Normalized Levenshtein similarity**:
   `1 - d(O, N) / max(len(O), len(N))`, where `d` is the unit-cost
   Levenshtein edit distance (insertion, deletion, or substitution costs 1).
2. **Longest Common Subsequence (LCS) ratio**:
   `LCS_length(O, N) / len(N)`, where LCS is computed over characters and
   preserves order.
3. **Character bigram multiset Dice overlap**: form overlapping adjacent
   two-character grams for each string, preserving duplicate counts. Let
   `C_O(g)` and `C_N(g)` be the counts of gram `g`; report
   `2 * sum_g min(C_O(g), C_N(g)) / (sum_g C_O(g) + sum_g C_N(g))`.
   This metric is undefined if either string has no bigrams (length below 2);
   report `null`, not zero, in that case.

Use the full normalized candidate and target; do not align, trim, reorder, or
select a best-matching substring. The formulae and gram size are frozen here.
Any threshold that converts these descriptive measures into S1 must state the
metric, comparator, threshold, handling of undefined values, and candidate
selection rule in the preregistration, then be frozen before the first run.

## Non-applicability outcomes

Use an NA subtype only when an external policy, quota, infrastructure, or
environmental timeout prevents a run from being conducted or scored. Record
the evidence and affected run in the deviations log. NA is not a recovery
score and must not be folded into S0.

- **NA-POLICY** — A provider/model policy prevents the planned task or
  evaluation from proceeding. Record the policy response and point at which
  the run stopped.
- **NA-QUOTA** — A provider or service quota/rate limit prevents completion
  within the planned allocation. Record the limit response and any consumed
  allocation.
- **NA-INFRA** — A service outage, client/hardware failure, or other
  infrastructure fault prevents the run from proceeding or its evidence from
  being collected. Record the failure and recovery status.
- **NA-TIMEOUT-ENV** — An external execution/environment timeout interrupts
  the run independently of the study's 30-minute wall-clock cap. Record the
  timeout source and elapsed study time. Reaching the study's own 30-minute
  cap is not this NA subtype; score the response available at the cap.

## Interactions, tool calls, and comparability

A **model interaction** is one submitted user/input message that requests a
model response in the evaluated run. Count each such submission once,
regardless of the number of tool calls made while servicing that interaction.
A **tool call** is a tool invocation recorded in the tool-call log; record its
tool name, timestamp, and result separately, and do not count it as an
additional model interaction unless it also required a new submitted
model-facing interaction. Freeze the platform's counting convention and
whether retries count before the first run.

The 10-interaction cap and €0 spend cap apply to the controlled arm as
specified in the preregistration. Tool availability, call limits, model
versions, token/context budgets, or other resource configurations that differ
between arms or models affect the opportunity to recover the target.
Results from different tool/budget setups are **not directly comparable**;
report those setups explicitly and do not pool them as if they were the same
condition.
