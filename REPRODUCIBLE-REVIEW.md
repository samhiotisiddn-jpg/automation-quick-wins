# Replaying a checkout event does not create a second order

A local demonstration for Python developers. Payments, fulfilment and bank settlement are different states.

## Reproduce the example

Use a fresh copy of the repository and Python 3.9+ (the verified cloud test ran Python 3.12). No API credentials or live service access are needed.

```bash
python3 -m unittest discover -s tests -v
bash payment_ping.sh examples/checkout.json --link plink_demo --price price_demo --amount 9700
```

The supplied fictional export contains two identical copies of one complete paid candidate plus one complete but unpaid session. Expected result:

```json
{"conflict": 0, "hold": 1, "invalid": 0, "paid_candidate": 1}
```

The term "paid candidate" is deliberate. The local file cannot prove that a provider charge or receipt exists, that the customer ordered the expected product, that a payment has not been refunded, or that the money is in a bank account.

## Prefer stable IDs to timestamps

Use the provider's stable session ID to recognise replay. Reject inconsistent repeats rather than accepting whichever copy happens to be processed last. Check the expected payment link, amount in minor units, currency, item price ID, quantity and status, and fail closed if an export is incomplete.

An inbound export is not an authoritative payment event. A real deployment must authenticate the provider, fetch fresh provider records, reconcile charges and refunds, confirm payer and order, and use durable idempotency before taking any external action. It must handle delayed methods and webhook retries. See [Stripe fulfilment documentation](https://docs.stripe.com/checkout/fulfillment) and [SQLite transaction documentation](https://sqlite.org/lang_transaction.html).

## Avoid deliberate privacy failures

A useful PM2 health summary has no reason to print process environment variables. An email triage count need not expose names, addresses, content or credentials. Use minimal inputs from authorized private exports, protect local files, and keep real records out of GitHub. The examples only report aggregates and do not send or restart anything.

## Try breaking the conditions

Run the tests for wrong price, wrong currency, partial export, duplicate ID and inconsistent repeat. Each is derived from a different acceptance criterion. The test suite also tests email opt-out precedence, quote-history handling and negative estimated return. This is a reproducible local demonstration, not a production integration or a customer case study.

AI assistance was used to draft and refine this technical explanation. The examples and results were checked using fictional inputs and local tests. Independent author review is required before publishing on a developer community.
