# Sourcing

> Read the approved brief. Calibrate on three accounts. Run both bounded search passes, verify fit and timing, identify a current relevant leader and their route, disposition each row, then score the whole screened pool and take the top eligible cohort.

## Ordered review

1. Read [the campaign](../campaign/brief.md) and initialize private candidate scratch. Log route, query, canonical domain and outcome for each distinct company. Dedupe shared buying teams or parents and hold ambiguous mergers or identity matches. Assign a stable account ID at first distinct review.
2. Calibrate on the first three plausible companies. Reopen the employer or project original and confirm the company uses the data environment. Check a current Data or Analytics leader and a LinkedIn route. Preserve a useful hold when one appears. Test the standard on the fictional AlderCart and BrackenDesk controls described in the [run log](../run/run-log.md). Keep fixtures outside the live funnel.
3. Run both routes under the brief. Initially reserve half of the review ceiling for each, counting calibration. Reallocate unused slots after a route exhausts. Record overlap and credit first discovery only. Review the entire bounded pool or stop on documented exhaustion. Log source-access failures separately from confirmed negatives.
4. Verify active status against the original employer application or an attributable rollout. Keep the source date and current check date distinct. Confirm the operating environment from an original source. Use a second fit source when the trigger does not establish the actual stack. Verify the contact's current Data or Analytics remit and route. Add exact initiative ownership when the evidence supports it. Hold stale, inaccessible or conflicting evidence and unresolved role matches. Exclude positive mismatches and known Dot customers. Leave private pipeline checks to Dot.
5. Record short public facts in `run/evidence.csv` and link the fit, trigger and owner evidence in `run/accounts.csv`. Keep person-specific routing evidence in private scratch. A corporate route can use `public_verified` with route evidence. For `private_checked` leave the route ID blank and state the basis without contact details. Keep the date and status consistent with the trigger. Use the exact headers in the saved CSVs.

## Score and freeze

| Field | Anchors |
|---|---|
| Fit, 0–3 | 0 mismatch, 1 plausible only, 2 verified environment and workflow, 3 explicit workflow match with evidence of a relevant Dot use case. |
| Intent, 0–4 | 0 absent or contradicted, 1 context, 2 possible or stale event, 3 current investment, 4 explicit current demand for an outside tool for the same workflow. |
| Owner, 0–2 | 0 unresolved, 1 current relevant Data or Analytics leader and practical route, 2 confirmed ownership of the specific initiative and a route. |
| Corroboration, 0–1 | 1 for independent primary support for timing or the specific use case beyond the evidence needed to qualify, otherwise 0. |

Require fit ≥2, intent ≥3 and owner ≥1, plus all evidence, route and demo exclusion checks. Rank eligible rows by total, intent, fit and owner descending, then ID ascending. Confidence is medium from 6–8 and high from 9–10. Keep original status dates in ISO format. A checked-current status may lack an original date when the source establishes that the action remains open or ongoing.

Freeze records within the approved count, report eligible rows below the cut and reconcile the by-route funnel in `run/run-log.md`. Retest a qualifying trigger and a hold. If sourcing falls short, preserve the exact count against the original target and ceiling and take the cohort decision to Andrejs.
