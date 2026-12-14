# Dot GTM experiment

By Andrejs · December 2026

I built a first outbound campaign for [Dot](https://www.getdot.ai/) before applying for the Founding GTM Engineer role. It's a dry run, so nothing was sent.

**[Read the one-page overview →](https://claude.ai/artifact/GujirXeJDNAWaLpJbSPbR4)**

## What's inside

- **Thesis.** Heads of Data at UK/EU B2B software companies who are hiring for self-service analytics are already paying to fix the problem Dot fixes.
- **Accounts.** 10 companies with a live hiring signal, chosen from 33 reviewed. Each one is scored 0–10 and backed by public sources.
- **Messages.** LinkedIn openers for 5 example accounts, in two modes: a short observation with an easy question, or the live hire with a direct offer.
- **Offer.** A free two-week pilot. The buyer picks three questions they already know the answers to, asks them in Slack, and judges whether Dot gets them right. These terms are a proposal for Dot to confirm.

## How it works

1. **Research.** Three buyer theses are compared against Dot's case studies and live public signals. One is chosen.
2. **Brief.** The chosen thesis becomes one campaign file: buyer, signal, offer and channel.
3. **Agents.** Each role (sourcing, GTM, SDR) is a plain prompt file. An AI session runs them in order, and each one reads the previous step's output.
4. **Run.** Sourcing writes the accounts and their sources to two CSVs. The SDR role turns them into messages and a call brief.
5. **Check.** A Python script validates the CSVs and recomputes every score, so anyone can verify the results.
6. **Human gate.** The process stops for approval after research, and nothing is sent without sign-off.

## Where things are

| File | What it holds |
|---|---|
| [`research/buyer-options.md`](research/buyer-options.md) | Three buyer theses compared, and why this one was chosen |
| [`campaign/brief.md`](campaign/brief.md) | The campaign: buyer, signal, offer, channel |
| [`agents/`](agents/) | Prompts for the sourcing, GTM and SDR roles |
| [`run/accounts.csv`](run/accounts.csv) | The 10 accounts with their scores |
| [`run/evidence.csv`](run/evidence.csv) | The public source behind every claim |
| [`run/messages.md`](run/messages.md) | Openers, the offer and a call brief |
| [`run/run-log.md`](run/run-log.md) | What was searched, kept and dropped |
| [`scripts/review_run.py`](scripts/review_run.py) | Checks the data and recomputes every score |

## Rerun the check

```sh
python3 scripts/review_run.py --expected-count 10
```

To rerun the whole campaign with an AI agent, start with [AGENTS.md](AGENTS.md).

## Notes

- Contacts appear by role only. Names and profiles stay private.
- Proof figures are quoted from Dot's own case studies.
- Job posts open and close fast, so recheck each source before using it.
