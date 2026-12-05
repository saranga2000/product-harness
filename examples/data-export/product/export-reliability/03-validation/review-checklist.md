# T5: Governance requirements review (H5)

- **Tests:** H5: export permission by role, personal-data masking and an audit log are required by regulated accounts and unblock the $210k renewal [INT-03]
- **Success if:** a named requirements list is signed off by the customer's compliance director and our security/legal reviewer, and ≥5 accounts are regulated (G4 query)
- **Kill if:** the customer needs something we can't deliver by Q3 → escalate the renewal to leadership now
- **Who:** the INT-03 compliance director (45-minute call), our security lead, our legal/privacy counsel · **Effort:** 1 week elapsed
- **Report back:** paste call notes and the signed-off list; they become INT-04 and DOC-02

## Message to the customer
> Thanks for being direct about the audit finding on exports. Before we design anything, we'd like 45 minutes to get your exact requirements right, so what we build passes your audit the first time. Could you bring whoever owns the audit finding? We'll send a one-page summary afterwards for you to correct.

## Questions for the customer (past behaviour and hard requirements)
1. Walk us through the audit finding: what exactly did the auditor ask for, and what evidence did you have to show?
2. Today, who in your account exports data, and for what? Which of those should be allowed to?
3. Which fields count as personal data for you? Who decides that, and does it change?
4. When someone exports, what must be recorded (who, when, what fields, how many rows, where it went)? How long must the record be kept, and who needs to see it?
5. If a user needs unmasked data for a legitimate reason, how should they get it today?
6. What does "resolved by Q3" mean concretely: a feature in production, a written commitment, a roadmap date?

Listen for: requirements stated by the auditor vs nice-to-haves; anything we can't build by Q3.

## Questions for our security / legal reviewer
These need a qualified person's answer; the harness does not answer them.
- Does masking at export time meet the customer's obligation, or must masking also apply in the product's UI?
- What retention period and access controls does the audit log itself need?
- Do we take on any new obligation by storing finished export files for background delivery (H3)?
- Does the bot-login pattern [INT-02, TKT-02#T-4175] breach our terms or create liability for us?

**Facts the reviewer will need:** which fields we store and how they're tagged; where export files would be stored and for how long; current roles and permissions; the customer's contract terms on data handling.

**Decision this unblocks:** whether governance is in v1 scope with a fixed date, and whether H3 (stored files) needs extra controls.
