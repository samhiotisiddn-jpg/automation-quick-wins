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
