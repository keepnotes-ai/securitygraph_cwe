---
_id: "CWE-76"
title: "Improper Neutralization of Equivalent Special Elements"
related:
  - "[[CWE-75|Failure to Sanitize Special Elements into a Different Plane (Special Element Injection)]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
likelihood_of_exploit: "High"
taxonomy_mappings:
  taxonomy_name: "PLOVER"
  entry_name: "Equivalent Special Element Injection"
---

## Description

The product correctly neutralizes certain special elements, but it improperly neutralizes equivalent special elements.

## Extended Description

The product may have a fixed list of special characters it believes is complete. However, there may be alternate encodings, or representations that also have the same meaning. For example, the product may filter out a leading slash (/) to prevent absolute path names, but does not account for a tilde (~) followed by a user name, which on some *nix systems could be expanded to an absolute pathname. Alternately, the product might filter a dangerous "-e" command-line switch when calling an external program, but it might not account for "--exec" or other switches that have the same semantics.

## Common Consequences

- **Impact:** Other
  **Scope:** Other

## Potential Mitigations

- **Phase:** Requirements
  Programming languages and supporting technologies might be chosen which are not subject to these issues.

- **Phase:** Implementation
  Utilize an appropriate mix of allowlist and denylist parsing to filter equivalent special element syntax from all input.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-75|Failure to Sanitize Special Elements into a Different Plane (Special Element Injection)]]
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

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-137|Data Neutralization Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings, Weakness_Ordinalities
- 2009-10-29 — CWE Content Team — MITRE: updated Description, Other_Notes
- 2010-06-21 — CWE Content Team — MITRE: updated Description, Name
- 2010-12-13 — CWE Content Team — MITRE: updated Description
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-05-03 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature, Likelihood_of_Exploit, Modes_of_Introduction, Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Relationships
