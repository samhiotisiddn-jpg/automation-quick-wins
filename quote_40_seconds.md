# Quote-to-cash workflow checklist

An illustrative workflow for moving a business enquiry toward an agreed engagement, verified payment and documented handover. It is not an automated checkout or fulfilment system, and the time to receive payment depends on the customer and provider.

## 1. Intake

Collect a contact name, business email and concise description of the workflow needing improvement. Keep enquiries private; record a stable enquiry ID so repeat submissions can be recognised.

## 2. Confirm scope and proposal

Describe the problem in the customer's words, the deliverables, required access, exclusions, price and delivery window. Review the proposal before sending. For the current IronVision Nexus A$299 workflow audit, see the [README](README.md#need-help-with-a-real-business-workflow) and enquire before payment.

## 3. Payment

After scope and payment arrangements are agreed, provide the verified payment route for that engagement. Confirm the correct merchant account, offer, currency, payment status and amount with the provider. A link opening or an enquiry being received is not proof of payment or settlement.

## 4. Payment notification and customer onboarding

The example `payment_ping.sh` polls recent Stripe charges and sends an operator notification to Telegram. It does **not** send a customer welcome email, verify a matching customer contract, or deliver purchased work. Treat it as an illustrative notification script only; verify positive payment status, secure credential handling, recipient permissions and idempotency before any live use. Keep customer data out of shared channels.

An independent onboarding step can prepare a customer welcome draft after the actual payment and agreed scope have been reconciled. Record the payment ID and delivery milestone, check whether the welcome has already been sent, and confirm any outbound communication before sending.

## Operating checks

- Keep one active offer and a clear scope for each engagement.
- Deduplicate inbound enquiries and payment events.
- Hold conflicting or incomplete records for review.
- Distinguish paid, settled, signed and delivered; do not infer one from another.
- Do not promise immediate or automatic delivery unless tested for that specific offer.
