# <initiative name>: acceptance tests
# Source: 05-prd.md v<N>. One or more scenarios per P0 requirement, tagged with its ID.
# Plain language: a product person should be able to read every line.

Feature: <the capability, in a sentence>

  Background:
    Given <state shared by the scenarios below>

  @R1
  Scenario: <the main behaviour>
    Given <starting situation>
    When <the user does something>
    Then <what they see or get>

  @R1
  Scenario: <the edge or failure case the PRD names>
    Given <…>
    When <…>
    Then <…>
