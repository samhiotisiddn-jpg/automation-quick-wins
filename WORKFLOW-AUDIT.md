# One workflow: evidence, intake and expected value

This is a **synthetic reliability demonstration**, not a customer case study or a claim of savings already achieved. It shows how IronVision Nexus approaches a practical business workflow before connecting live systems.

## Example: enquiry to job draft

A service business receives customer enquiries. The first stage is to record each unique enquiry, identify missing or inconsistent data, and prepare a draft job or follow-up for review. The ledger stays the source of truth; a model may help with drafting but does not override the record.

| Test | Expected behavior | Observed in local Python/SQLite lab |
|---|---|---|
| First event | One record | Accepted |
| Identical repeat | No second enquiry | Duplicate recognized |
| Draft re-run after restart | No second draft | Already drafted |
| Same ID, changed content | Hold, don't overwrite | Conflict recorded; previous draft removed |
| Backup restore | Independent readable backup | Integrity check passed |

The local demonstration used fictional inputs and no external accounts. It did not send messages, create production ServiceM8 jobs or exercise real client data. An adapter to your actual software must be agreed and tested separately.

## Verified demonstration: review before a CRM write (31 December 2026)

The latest synthetic test has two distinct parts:

| Proof | Actual result |
|---|---|
| n8n batch review | Imported and executed in an isolated n8n 2.50.22 runtime: six fictional events, two ready for review, one duplicate, one incomplete and two conflicting. |
| Durable Python/SQLite review | 20 automated checks passed, including 16 independent concurrent processes submitting the same fictional event: one review candidate, 15 duplicates. |
| Changed or missing inputs | Changed payloads are held as conflicts; incomplete inputs are held for review. |
| Recovery | A simulated transaction failure rolled back; a backup restored with its original key recognized the replay. |

The two components were tested separately, **not** deployed to a live CRM or connected to each other. Twelve JavaScript checks also passed for the n8n batch logic. No real customer records, paid model calls, outbound messages or third-party CRM writes were involved. These are reproducible engineering tests, not customer case studies or proof of exactly-once delivery.

If you're commissioning an integration, the useful first question is: can one existing form, one destination and one stable event ID be mapped with a secure, authorized test environment? [Request a scoped one-workflow assessment](https://samhiotis.wixforms.com/f/7543664809208710151).

## What a reliable enquiry workflow should prove

If a form submission, email enquiry or booking request fails to become a usable record, it can cost the business a follow-up. Start with observable outcomes rather than a promise to automate everything.

| Acceptance check for a future implementation | Evidence required |
|---|---|
| One valid enquiry becomes one usable record | Compare source event and destination record with a fictional example. |
| Replaying the same event creates no extra record or message | Repeat the exact event after a restart; compare counts. |
| Missing information goes to review | Submit a fictional enquiry without a required field; verify it does not become a ready job. |
| Failed capture or notification is visible | Simulate a failure in an authorized test environment; check that the owner can see the failure and recover without guessing. |
| The owner can pause and maintain the workflow | Verify business-owned access, documented recovery, and a handover checklist. |

These are proposed acceptance criteria to agree with you; they are not claims that a live integration has passed. Time targets, concurrent submissions, third-party software permissions, and any recurring charges depend on the actual systems. The A$299 audit delivers a workflow map, a prioritized risk list and an implementation plan, including which tests would be needed. It does not include a production integration.

## The maths of a useful automation

Before discussing a build, measure:

- N = real workflow occurrences per month.
- t0 = observed average minutes per occurrence before the change.
- t1 = measured minutes per occurrence after the change, including review time.
- C = fully loaded cost per staff hour.
- M = additional monthly operating cost.
- I = one-time implementation cost.

Monthly hours saved = N × (t0 - t1) / 60. A negative value means the workflow consumes more time after the change.

Estimated monthly capacity value = hours saved × C. Estimated net benefit = capacity value - M. Time saved is not guaranteed cash savings; actual cash impact depends on how freed capacity is used.

Simple payback in months = I / monthly net benefit, when benefit is greater than zero. A nonpositive result is a reason to reconsider the build, not a reason to inflate the estimate.

Example for illustration only: 80 enquiries per month, 12 minutes reduced to 5, A$35/hour, A$0 added monthly cost. The estimate is 9.33 hours and approximately A$327 per month of staff capacity value before other costs. Actual results depend on measured volume, error rate, access and operating expenses. We do not guarantee savings.

## What happens after the enquiry

A typical fictional intake is `E-001` (complete), an exact replay of `E-001` (duplicate), `E-002` (missing a required job description), then a reply to `E-001`. The proposed acceptance outcome is one reviewable record for E-001, no extra record from replay, E-002 held for missing details, and the reply linked to the existing record. A simulated authorized destination outage should be visible and allow safe recovery. This sequence illustrates requirements; it is **not** evidence of a deployed customer integration.

1. We confirm the workflow, authorized system owner, decision-maker, budget and acceptance criteria.
2. We agree the one-workflow scope, price, payment route and expected delivery date in writing. Do not send passwords, API keys or actual customer records.
3. After confirmed payment and necessary information, we prepare the written assessment and recommendations. Any production integration is separately scoped and quoted.
4. We check the agreed deliverables with you and document the handover. A genuine reply or support request stays in the same thread; opt-outs are respected.

## Start a scoped enquiry

For an **A$299 fixed-scope automation audit**, tell us:

1. Which repetitive workflow you want to improve.
2. Which systems you already use.
3. Approximate frequency and time spent per occurrence.
4. What a correct result looks like and which exceptions need review.
5. Your desired outcome and timing.

No passwords, real customer records or API keys are needed for the first discussion.

[Open the project enquiry form](https://samhiotis.wixforms.com/f/7543664809208710151) or [email an enquiry](mailto:sam.hiotis@gmail.com?subject=IronVision%20Nexus%20automation%20enquiry&body=Workflow%3A%0ASystems%3A%0AMonthly%20volume%20and%20time%3A%0ASuccess%20criteria%20%2F%20exceptions%3A%0ADesired%20outcome%20and%20timing%3A%0A)

The audit covers one workflow, a written map, prioritised improvements, risks and an implementation roadmap. Confirm scope, delivery timing and the applicable payment route before paying. A separate build is quoted if needed.
