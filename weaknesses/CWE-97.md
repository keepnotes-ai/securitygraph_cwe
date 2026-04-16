---
_id: "CWE-97"
title: "Improper Neutralization of Server-Side Includes (SSI) Within a Web Page"
related:
  - "[[CWE-96|Improper Neutralization of Directives in Statically Saved Code ('Static Code Injection')]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Server-Side Includes (SSI) Injection"
  -
    taxonomy_name: "WASC"
    entry_id: "36"
    entry_name: "SSI Injection"
related_attack_patterns:
  -
    capec_id: "101"
  -
    capec_id: "35"
---

## Description

The product generates a web page, but does not neutralize or incorrectly neutralizes user-controllable input that could be interpreted as a server-side include (SSI) directive.

## Common Consequences

- **Impact:** Execute Unauthorized Code or Commands
  **Scope:** Confidentiality, Integrity, Availability

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-96|Improper Neutralization of Directives in Statically Saved Code ('Static Code Injection')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Technologies

- Class: Web Based Undetermined prevalence
- Name: Web Server Undetermined prevalence

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-101
- CAPEC-35

## Notes

- **Relationship:** This can be resultant from XSS/HTML injection because the same special characters can be involved. However, this is server-side code execution, not client-side.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2009-10-29 — CWE Content Team — MITRE: updated Other_Notes, Relationship_Notes
- 2010-02-16 — CWE Content Team — MITRE: updated Taxonomy_Mappings
- 2010-06-21 — CWE Content Team — MITRE: updated Description, Name, Type
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-05-03 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Modes_of_Introduction, Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Relationships, Weakness_Ordinalities
