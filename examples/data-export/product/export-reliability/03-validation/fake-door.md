# T6: "Schedule export" fake door (H6)

- **Tests:** H6: mid-market and enterprise accounts want scheduled exports and some will pay
- **Success if:** ≥10% of accounts that see the option click it, and ≥3 agree to a paid pilot · **Kill if:** <3% click
- **Who:** all mid-market + enterprise users who open the export dialog · **Duration:** 3 weeks · **Effort:** 2 days (Eng + PM)
- **Runs only if** T1 succeeds (02-hypotheses test sequence)
- **Report back:** click and form counts by account and plan → registered as EXP-01; pilot replies → INT-xx

## What users see
A secondary button in the export dialog, next to **Download CSV**:

> **Schedule this export** · *New*

On click, a short panel:

> **Scheduled exports are coming soon**
> Get this export delivered automatically, every day or week, to email, Google Sheets or your cloud storage. No more waiting for downloads.
> - Runs in the background, even for millions of rows
> - Delivered where your team already works
> - Every delivery logged for your admins
>
> **Where should it go?** ( ) Email ( ) Google Sheets ( ) S3 / cloud storage ( ) Somewhere else: ____
> **How often?** ( ) Daily ( ) Weekly ( ) Other
> [ Notify me when it's ready ]   ☐ I'd like to join a paid early-access pilot
>
> *We're building this now. We'll only use your answer to plan it and to contact you about it.*

## What counts as a signal
- **Click** on "Schedule this export" (interest) → counted once per account
- **Form submitted** (stronger interest) → shows destination and frequency demand
- **Pilot box ticked** → PM follows up within 2 days with a price; counts toward "≥3 agree to pay" only if they accept a price in writing

## Honesty rules
- Never imply the feature exists; the panel says "coming soon" before anything else.
- No payment is taken in this test.
- Remove the button when the test ends, and email everyone who submitted the form with the outcome.

## Must not do
Show the button to accounts flagged in G4 as regulated without the "logged for your admins" line, or launch before T5 confirms that scheduled delivery won't conflict with their governance requirements.
