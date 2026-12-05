# Governance review (T5)

## Call with the customer's compliance director, 2026-03-03 (45 min)
Attended: compliance and security director and their internal audit lead (health-data company, Enterprise, $210k ARR); our PM and security lead.

What the auditor asked for (their words, paraphrased by the PM where marked):
- "Show us who can export patient-linked data, and prove nobody else can." → needs export permission by role.
- "Exports must not contain identifiers unless the person has a documented reason." → personal-data columns masked by default; a separate "export unmasked" permission.
- "Every export must be logged: who, when, which fields, how many rows." Kept for 13 months; their admins must be able to view and download the log.
- Deadline: in production by **2026-09-30**; the auditor re-checks in October.
- Nice to have, not required by the auditor: an approval step before large unmasked exports.

PM sent a one-page summary on 2026-03-04. The director replied on 2026-03-05: "This matches what the auditor needs. Confirmed." (email on file)

## Our security lead and privacy counsel, written answers 2026-03-06
- Masking at export time is enough for this customer's finding; masking inside the product screens is not required by their contract.
- Audit log: keep 13 months, only the customer's admins and our support (with the customer's permission) can read it.
- Stored export files (background exports): acceptable if encrypted, deleted automatically after 7 days, and the download link requires sign-in. Must be added to our data-processing terms before launch.
- Bot logins (sharing a user's credentials with a script) breach our terms of service, section 4.2. Handle through account managers, not product changes.
