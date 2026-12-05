# Export reliability: acceptance tests
# Source: 05-prd.md v2. One or more scenarios per P0 requirement, tagged with its ID.
# Plain language: a product person should be able to read every line.

Feature: Exports of any size finish, and admins control who exports personal data

  Background:
    Given the new export is switched on for the account "Acme Health"
    And "Ana" is an analyst at Acme Health whose role may export
    And "Sam" is an admin at Acme Health

  @R1
  Scenario: A large export finishes after the user leaves the page
    Given a report with 500,000 rows
    When Ana starts a CSV export and closes the browser tab
    Then Ana gets an email with a link and a notice in the product when the file is ready
    And the file opens with 500,000 data rows

  @R2
  Scenario: Small exports still download straight away
    Given a report with 5,000 rows
    When Ana starts a CSV export
    Then the file downloads in under 10 seconds without an email

  @R3
  Scenario: A link only works when signed in as the requester or an admin
    Given Ana's export is ready
    When someone opens the link without signing in
    Then they see the sign-in page and no data
    When "Lee", a non-admin colleague, signs in and opens Ana's link
    Then Lee is told the export belongs to someone else

  @R3
  Scenario: Files expire after 7 days
    Given Ana's export finished 8 days ago
    When Ana opens the link
    Then she is told the file has expired and is offered to run the export again
    And the file no longer exists in storage

  @R4
  Scenario: A role without export permission can't export
    Given Sam has removed export permission from the "Viewer" role
    When "Vic", a Viewer, opens a report
    Then the export button is disabled
    And Vic sees who to ask for access

  @R5
  Scenario: Tagged columns are masked for roles without "export unmasked"
    Given the columns "email" and "patient_ref" are tagged as personal data
    And Ana's role does not have "export unmasked"
    When Ana exports a report containing both columns
    Then both columns are masked in the file
    And the file name says it is masked
    And the export screen lists the masked columns and who can grant access

  @R5
  Scenario: Admins can tag any column as personal data
    When Sam tags the column "date_of_birth" as personal data
    Then the next export by Ana masks "date_of_birth"

  @R5
  Scenario: Roles with "export unmasked" get the real values
    Given Sam has given Ana's role "export unmasked"
    When Ana exports a report containing "email"
    Then the email values are in the file unmasked
    And the file name does not say it is masked

  @R6
  Scenario: Exports and permission changes are recorded and can't be changed
    Given Ana exported a report and Sam changed the "Viewer" role's export permission
    When Sam downloads the audit log
    Then it lists Ana's export with time, columns, row count, masked or not, and delivery
    And it lists Sam's permission change with time and what changed
    And no one, including Sam, can edit or delete either entry

  @R7
  Scenario: Every finished export is measured
    When Ana finishes one small export and one background export
    Then two "export_completed" events are recorded with account, row count, duration, delivery, personal-data columns yes or no, and role

  @R9
  Scenario: Users can find their recent exports
    Given Ana has one running and one finished export
    When Ana opens "My exports"
    Then she sees both, with status "running" and "ready"
