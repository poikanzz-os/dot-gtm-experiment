# Run the Dot GTM experiment

Read [README.md](README.md), [research/buyer-options.md](research/buyer-options.md), and [campaign/brief.md](campaign/brief.md) in that order. Read the relevant agent guide before running each role. Then inspect the existing [run log](run/run-log.md) and both CSVs. Keep new candidates, contact checks and `state.md` in a private sibling directory outside Git. Record phase, last completed step, pending decision, approved target, segment, geography, warehouse, buyer, signal, offer, channel, and next action. Date each transition. On resume, start at the first incomplete step and preserve earlier evidence.

1. **Research → selection.** Use the option memo to compare buyer, timing signal and channel. For a new or changed campaign mark state `phase=awaiting_selection` and wait for Andrejs's decision before drafting or sourcing for that campaign. The selection already in this repo governs a same-brief rerun.
2. **Brief.** [GTM](agents/gtm.md) turns the dated selection into the campaign brief, with thresholds, queries, a proof-backed offer, channel and measurement.
3. **Source → score.** [Sourcing](agents/sourcing.md) owns the candidate decisions, evidence and shortlist. Calibrate, run both passes, verify source truth and rank only eligible companies.
4. **Draft.** [GTM](agents/gtm.md) selects the shortlisted accounts and owns the email lane. [SDR](agents/sdr.md) owns LinkedIn drafts and the call brief. Carry account and evidence IDs into the handoff.
5. **Review → publish.** Run the README validator. Reopen the original trigger and current owner sources, review the public file list and check each opener sentence against its source. Reconcile the route funnel and public exclusions. A shortfall goes to Andrejs for a cohort decision. Require an explicit approval to publish.

## Checks before review

Capture distinct fit and trigger facts. They may come from the same original source. Require a current relevant data leader and a checked route. Verify exact rollout ownership when it is publicly evidenced. The shortlist must satisfy fit ≥2, intent ≥3 and owner ≥1. Score ranges are fit 0–3, intent 0–4, owner 0–2 and corroboration 0–1. Recompute total and sort descending by total, intent, fit, owner, then ascending by account ID. A score of 6–8 is medium and 9–10 is high. See [the sourcing scoring rubric](agents/sourcing.md#score-and-freeze) for scoring anchors and [the campaign brief](campaign/brief.md#trigger-and-source-instructions) for freshness.

The CLI checks CSV structure and consistency. The reviewer checks whether claims are supported, dates and owner remain current, the route and customer exclusions were checked, and contact details stayed in private scratch. On a passing run stage only the listed repository files, review the full staged diff for private data, run `git diff --check --cached`, commit locally and repeat the validator from a fresh clone.

## Fresh-session rerun

> Read `AGENTS.md`, the selected option and `campaign/brief.md`. Run the README check against the published data. Then create the disposable clone and scratch below, initialize state for a fresh cohort under the accepted brief, and repeat the sourcing run with new check dates. Report changes to yield. Use public web sources and Python. If web access is unavailable, validate the saved run offline and report that a new sourcing run is blocked.

```sh
rerun_root="$(mktemp -d)"
git clone --quiet --no-local . "$rerun_root/repo"
mkdir -m 700 "$rerun_root/work"
cd "$rerun_root/repo"
# Write the new cohort only in this clone. Use "$rerun_root/work" for scratch state.
```
