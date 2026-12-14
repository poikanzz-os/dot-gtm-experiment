# Dot GTM experiment
Prepared for Andrejs · Private dry run · December 14, 2026

**Result: 1 qualified account from 30 reviewed, against a target of 10.** The experiment asks whether a live, governed self-service hire or rollout produces a credible reason to contact the Head of Data or Analytics at a UK/EU B2B software or fintech platform. The proposed offer is a three-question workflow check on LinkedIn.

- Employer postings surfaced 19 unique accounts and yielded the sole qualifier. Engineering and implementation sources surfaced 11 additional accounts and zero qualifiers. One account appeared in both routes. Across the two routes, 19 accounts were held and 10 excluded.
- **Eye Security** is hiring someone to build verified questions that help colleagues explore data independently. An implementation report identifies the functional data leader and documents an existing Snowflake, dbt and Metabase environment. The live hire establishes investment. The team already uses a catalog through Claude and the report describes preparation for Slack, so continued coverage is an open question. [Employer listing](https://jobs.ashbyhq.com/eye-security/62a613a2-842e-4296-8ef6-71707110856e/) · [Implementation report](https://www.dawiso.com/case-study/eye-security)
- **Pleo was held.** The current employer page listed the role and its form was open, while an older posting showed a September deadline. The current opening describes semantic-layer tooling selection. A reachable individual with the exact current rollout remit could not be confirmed. [Current listing](https://www.pleo.io/en/careers/positions/f7088170-f17d-4eb1-b6e8-cb947d2bb769) · [Older listing](https://uk.linkedin.com/jobs/view/staff-analytics-engineer-at-pleo-4455976745)

Read the [approved brief](campaign/brief.md), the [run log](run/run-log.md), the [account row](run/accounts.csv), its [evidence](run/evidence.csv), and the [LinkedIn example and call brief](run/messages.md).

## Reproduce the check

Run the structural validator against the saved sample:

```sh
python3 scripts/review_run.py --expected-count 1
```

Use `--expected-count 10` to check the approved target. The saved run returns exit code 1 for that gate. To repeat sourcing, follow [AGENTS.md](AGENTS.md) using current sources in a separate checkout. Source availability, qualification and buying interest require manual evidence checks.

A later Dot pilot would test whether the workflow check earns substantive replies and held conversations with the owner after CRM suppression. This dry run measured source yield only.
