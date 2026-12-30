# Automation Quick Wins for Small Business
Practical, dependency-free Python review utilities from IronVision Nexus (Albury, NSW). Check enquiry handling, checkout exports, process reliability and workflow capacity before connecting live business systems.

| Start here | What you can review locally |
|---|---|
| `reply_sorter.py` | A synthetic email enquiry category without exposing the sender or body |
| `payment_ping.sh` | Matching checkout candidates, replay deduplication and exceptions |
| `watchdog.sh` | Process health from an explicitly supplied PM2 export |
| `review_tools.py roi` | Estimated time and capacity value under your own assumptions |

For business workflow assessment, see the [A$299 AI Automation Audit example, acceptance checks and intake](WORKFLOW-AUDIT.md). For developer reference, run the free examples below.

## Try the examples in two minutes
Requires Python 3.9+; the wrapper scripts also require Bash. No API key or network connection is needed.

```bash
python3 -m unittest discover -s tests -v
python3 reply_sorter.py examples/enquiry.eml
bash payment_ping.sh examples/checkout.json --link plink_demo --price price_demo --amount 9700
bash watchdog.sh examples/pm2.json
python3 review_tools.py roi 80 12 5 35 0
```

The synthetic examples return:
- one enquiry category, without printing the sender or message;
- one paid **candidate** and one hold after deduplicating an exact checkout replay;
- one online process and one needing review, without outputting process environment variables;
- 9.33 estimated staff hours and A$326.67 capacity value per month, under the example assumptions.

The checkout command requires a complete normalized export with the exact expected payment link, amount, currency and line-item price. A candidate is NOT proof of bank settlement, matched customer, charge reconciliation, refund/dispute status, delivery or an awarded job. Never fulfil from an untrusted export. The tools perform no sending, deployment, payment, credential handling, restart or external writes.

## What changed
The earlier examples accepted email credentials as command-line arguments, inspected full email headers, treated general paid charges as order evidence, sent details to a Telegram channel and restarted broad sets of PM2 processes. Those historical execution modes have been retired; these filenames now operate on expressly supplied local exports and return bounded aggregate review. Remove old cron entries rather than assuming they continue to behave the same way. Preserve exports privately, and do not commit live customer data or API secrets.

- [Reproduce the local checkout replay and review demonstration](REPRODUCIBLE-REVIEW.md)
- [Workflow example, value calculation and intake](WORKFLOW-AUDIT.md)
- [Quote-to-cash checklist](quote_40_seconds.md)
- [Campaign pilot](CAMPAIGN-PILOT.md)
- [Customer FAQ](FAQ.md)
- [Sovereign Node Blueprint compatibility and delivery](BLUEPRINT-COMPATIBILITY.md)

## Need help with one real workflow?
**A$299 AI Automation Audit (AUD)**: one workflow, written process map, prioritised improvements, risks and an implementation roadmap. Typical delivery in 48–72 hours after scope, payment and required information are confirmed. Analysis, not a production implementation.

[Project enquiry form](https://samhiotis.wixforms.com/f/7543664809208710151) or [business email](mailto:sam.hiotis@gmail.com?subject=IronVision%20Nexus%20automation%20enquiry). No passwords, API secrets or private customer documents are needed for an enquiry. No unrelated historical checkout links are recommended.

## License
MIT, as stated in the existing project documentation. See [LICENSE](LICENSE). The separately sold Blueprint package is not included in this repository.
