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

How a campaign moves from idea to ready-to-send messages.

```
 1. Compare three buyers              research/buyer-options.md
        │
        ▼
    ◆ You pick one
        │
        ▼
 2. Write the campaign                campaign/brief.md
        │
        ▼
 3. Find companies hiring for it      agents/sourcing.md
        │
        ▼
 4. Accounts and their sources        run/accounts.csv
        │                             run/evidence.csv
        ├──────────────────────┐
        ▼                      ▼
 5. Check data + scores    6. Write messages + call brief
    scripts/review_run.py     agents/gtm.md · agents/sdr.md
                               │
                               ▼
                           Ready-to-review messages
                           run/messages.md
                               │
                               ▼
                           ◆ You approve before sending
```

## How to use this repo

- **2 minutes:** read the [one-page overview](https://claude.ai/artifact/GujirXeJDNAWaLpJbSPbR4).
- **5 minutes:** follow one account end to end. Pick a row in [`run/accounts.csv`](run/accounts.csv), open its sources in [`run/evidence.csv`](run/evidence.csv), then read its message in [`run/messages.md`](run/messages.md).
- **Check it:** run `python3 scripts/review_run.py --expected-count 10`. It validates the data and recomputes every score.
- **Rerun it:** open an AI coding session (Claude Code or Codex) in this folder and ask it to follow [`AGENTS.md`](AGENTS.md). It runs each step in order and stops for your approval.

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

## Notes

- Contacts appear by role only. Names and profiles stay private.
- Proof figures are quoted from Dot's own case studies.
- Job posts open and close fast, so recheck each source before using it.
