# Automation Quick Wins for Small Business

Five examples and operational notes for reducing repetitive administrative work, maintained by **IronVision Nexus** (Albury NSW, Australia). Review configuration, access and failure handling before using them in a live environment; external service accounts may still be required.

---

## 1. `reply_sorter.py` — the follow-up leak fixer

An example that classifies unread replies by intent for manual review. The current example accepts credentials on the command line; avoid running it with real credentials until you have adapted it to a secure credential store.

## 2. `payment_ping.sh` — "did they pay?" killer

An example of checking Stripe payments and notifying a Telegram channel. Verify the correct account, paid status, duplicate handling and access permissions before relying on it for fulfilment.

## 3. `watchdog.sh` — the 2am restart you don't wake up for

An example process supervisor. Review the exact restart targets before applying it; absence of a notification is not evidence of healthy service.

## 4. `quote_40_seconds.md` — quote-to-cash checklist

A quote-to-cash workflow outline: intake → agreed proposal → verified payment → delivery coordination. Timing depends on the buyer and payment provider.

## 5. `cron_recipes.txt` — the autonomy layer

Illustrative cron scheduling notes for Linux and Termux. Check paths, permissions and secret handling before enabling scheduled jobs.

---

## Need help with a real business workflow?

**Current A$299 AI Automation Audit (AUD)**: one workflow, written map, prioritised improvements, risks and implementation roadmap. Typical delivery in 48–72 hours after scope, payment and required information are confirmed. Ask about your workflow before paying: [project enquiry form](https://samhiotis.wixforms.com/f/7543664809208710151) or [sam.hiotis@gmail.com](mailto:sam.hiotis@gmail.com?subject=IronVision%20Nexus%20automation%20enquiry).


[See the tested workflow example, ROI calculation and structured project intake](WORKFLOW-AUDIT.md). Also see the [campaign pilot](CAMPAIGN-PILOT.md) and [customer FAQ](FAQ.md).

### Archived pricing references (not current offers)

The following historical prices and destinations are retained for documentation only. They have not been reconciled to the current A$299 audit, and are not recommended checkout routes. Please use the enquiry link above to confirm the current scope and price before paying.

- Earlier Automation Audit — A$99: `https://buy.stripe.com/9B69ATgC01Ln9dTequ3gm06`
- Earlier Systems Package — A$499: `https://buy.stripe.com/4gMdR9clK0Hj3Tz5TY3gm00`
- Earlier Build Sprint — A$1,999: `https://buy.stripe.com/6oU8wP99y75H4XD2HM3gm04`
- Earlier Full Engagement — A$4,999: `https://buy.stripe.com/3cIeVdgC075HfCh5TY3gm05`

## License

MIT — use them, ship them, sell the time they save you.
