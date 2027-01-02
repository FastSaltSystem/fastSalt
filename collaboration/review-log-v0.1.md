# WISTR v0.1 design review log

[Review package](https://github.com/FastSaltSystem/fastSalt/releases/tag/v0.1) · [Review guide](../results/2026-12-30/README.md) · [Blank comment form](../results/2026-12-30/review-comments.csv) · [Decision log](../decisions/index.md)

The **30 December 2026** baseline pairs [fastSalt `055ee03`](https://github.com/FastSaltSystem/fastSalt/tree/055ee03e1a7e687a3f6e48cca13d9d5a9e339efb) with [fastSaltModels `1560906`](https://github.com/FastSaltSystem/fastSaltModels/tree/1560906bcaea5153a8f9470f7dd45b8f07b7514b). Both carry the `v0.1` tag. Record follow-up here so the distributed package and its blank form stay unchanged.

## Reviewer findings

No reviewer comments have been logged yet.

| ID and subject | Received | Priority | Owner | Status | Next action or resolution |
|---|---|---|---|---|---|

## Questions sent for review

These six topics come from the [original review guide](../results/2026-12-30/README.md#questions-for-independent-review). Use the question number to group related findings. Comments on other subjects are welcome.

| Question | Topic |
|---|---|
| Q1 | Tube bundle support and thermal contact |
| Q2 | Coolant inventory and available capacity in TK-401 |
| Q3 | Applicability of university analyses, including peak versus average tube wall temperatures |
| Q4 | Fuel maintenance tank capacity, stored level and cooling |
| Q5 | Evidence for absorber response and independence |
| Q6 | Lifting, inspection and service access |

## Related design findings

Keep reviewer comments here under their V01 IDs. When a comment concerns a [tracked inconsistency](../systems/inconsistencies.md), cross-reference both IDs. The entries below are internal follow-up to the review questions.

| Question | Related records |
|---|---|
| Q1 | [Generator loads](../systems/inconsistencies.md#inc-003) and [contact](../systems/inconsistencies.md#inc-015) |
| Q2 | [Storage allowance](../systems/inconsistencies.md#inc-001) |
| Q3 | [Michigan transients](../systems/inconsistencies.md#inc-018) and [MSU study](../systems/inconsistencies.md#inc-019) |
| Q4 | [Stored level](../systems/inconsistencies.md#inc-006) and [tank cooling](../systems/inconsistencies.md#inc-017) |
| Q5 | [Absorber evidence](../systems/inconsistencies.md#inc-020) |
| Q6 | [Tool clearance](../systems/inconsistencies.md#inc-004) and [lifting](../systems/inconsistencies.md#inc-012) |

## Recording a comment

1. For each distinct issue from an email or a returned form, assign the next permanent ID, starting with `V01-001`. Keep any reviewer-supplied ID in the source field. Link repeat reports to the existing entry.
2. Add a row under **Reviewer findings** and copy the template below into **Review records**. Link the ID to its heading, for example `[V01-001](#v01-001)`. Remove the empty-log sentence with the first entry.
3. Summarize the concern in the reviewer's terms. Keep private correspondence and contact details out of the public repository. Use a name only with permission. Leave unknowns marked `Pending`.
4. Update the row and append dated notes as work progresses. Use **Open**, **In review**, **Deferred** or **Closed**. For a deferral, name the trigger for reconsideration. For closure, record the decision and rationale, any resulting changes and how they were checked. If no change is needed, explain why.

## Review records

### Entry template

```markdown
### V01-001

- **Subject** —
- **Source** — Date received (YYYY-MM-DD), reviewer or role, email or form, original ID
- **Scope** — Discipline, question number if applicable, drawing or worksheet, revision, page and tag or equation
- **Observation** —
- **Consequence** —
- **Evidence or proposed check** —
- **Disposition and rationale** — Pending
- **Changes** — Link to any decision, pull request or commit in either repository and identify the resulting version
- **Verification and closure** — Evidence, checked by and date

| Date | Action, response or decision | Reference |
|---|---|---|
```
