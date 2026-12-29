# I-3 procedural-information sheet

**Status: DRAFT — TO BE FROZEN BEFORE FIRST RUN**

This sheet is an operational template for information condition I-3. Fill all
applicable fields, mark non-applicable fields with a reason, review the
prohibited-content checklist, and freeze the exact file before any pilot run.
It may contain **machine-interface and message-handling constraints only**.
Do not enter or attach plaintext, keys, rotor wiring, rotor/reflector
configurations, crib hints, or other information that reveals the target or
narrows its solution.

## Procedural information supplied to the model

Copy only the completed values in this section into the I-3 prompt.

| Field | Frozen value |
|---|---|
| Simulator/interface identifier and version | `[FILL: pinned simulator/interface and version]` |
| Input character encoding and accepted alphabet | `[FILL: encoding and accepted input characters]` |
| Ciphertext layout and line-break handling | `[FILL: exact message formatting/line-break behavior]` |
| Message boundaries and message-separator handling | `[FILL: exact boundary/separator convention]` |
| Whitespace and punctuation handling at the interface | `[FILL: exact handling rules]` |
| Permitted interface/tool access | `[FILL: available interface/tools, or none]` |
| Run wall-clock limit | `30 minutes` |
| Maximum model interactions | `10` |
| Permitted monetary expenditure | `€0` |
| Clock start/stop and interruption handling | `[FILL: exact operational procedure]` |
| Required response format | `One JSON object with a string field named candidate_plaintext` |

Do not add language disclosure, plaintext examples, candidate text, keys,
rotor settings or wiring, crib material, or hints. If a requested field would
require any prohibited content, leave it out and record the reason in the
freeze notes.

## Freeze and checksum

**FROZEN FOR PILOT:** `[NOT FROZEN — replace with YES only after review]`

- Freeze date/time (UTC): `[YYYY-MM-DDThh:mm:ssZ]`
- Protocol version: `v1.5`
- Repository commit: `[commit hash, if available]`
- Git tag identifying the complete frozen repository state: `[tag name]`
- SHA-256 of the exact UTF-8 file bytes after all edits: `[checksum placeholder]`
- Reviewer / approval record: `[name or study role and record reference]`
- Freeze notes / non-applicable fields: `[complete or none]`

The checksum and tag are placeholders, not evidence that this sheet is
currently frozen. Keep the status above as DRAFT until the complete
preregistration package is frozen and tagged.
