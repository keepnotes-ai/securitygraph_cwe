---
_id: "CWE-75"
title: "Failure to Sanitize Special Elements into a Different Plane (Special Element Injection)"
related:
  - "[[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]"
abstraction: "Class"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  taxonomy_name: "PLOVER"
  entry_name: "Special Element Injection"
related_attack_patterns:
  -
    capec_id: "81"
  -
    capec_id: "93"
---

## Description

The product does not adequately filter user-controlled input for special elements with control implications.

## Common Consequences

- **Impact:** Modify Application Data, Execute Unauthorized Code or Commands
  **Scope:** Integrity, Confidentiality, Availability

## Potential Mitigations

- **Phase:** Requirements
  Programming languages and supporting technologies might be chosen which are not subject to these issues.

- **Phase:** Implementation
  Utilize an appropriate mix of allowlist and denylist parsing to filter special element syntax from all input.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

## Weakness Ordinalities

- Primary
- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]

## Vulnerability Mapping Notes

**Usage:** Discouraged

**Reason:** Potential Deprecation

**Rationale:** This CWE entry might be under consideraton for deprecation, as it is not easily distinguishable from CWE-74.

**Comments:** N/A

## Related Attack Patterns

- CAPEC-81
- CAPEC-93

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2010-12-13 — CWE Content Team — MITRE: updated Description
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-05-03 — CWE Content Team — MITRE: updated Potential_Mitigations, Related_Attack_Patterns
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Modes_of_Introduction, Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Weakness_Ordinalities
