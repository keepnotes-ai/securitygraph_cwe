---
_id: "CWE-5"
title: "J2EE Misconfiguration: Data Transmission Without Encryption"
related:
  - "[[CWE-319|Cleartext Transmission of Sensitive Information]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  taxonomy_name: "7 Pernicious Kingdoms"
  entry_name: "J2EE Misconfiguration: Insecure Transport"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
---

## Description

Information sent over a network can be compromised while in transit. An attacker may be able to read or modify the contents if the data are sent in plaintext or are weakly encrypted.

## Common Consequences

- **Impact:** Read Application Data
  **Scope:** Confidentiality

- **Impact:** Modify Application Data
  **Scope:** Integrity

## Potential Mitigations

- **Phase:** System Configuration
  The product configuration should ensure that SSL or an encryption mechanism of equivalent strength and vetted reputation is used for all access-controlled pages.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-319|Cleartext Transmission of Sensitive Information]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

- **Phase:** Operation

## Applicable Platforms

### Languages

- Name: Java Undetermined prevalence

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1402|Comprehensive Categorization: Encryption]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1437|OWASP Top Ten 2025 Category A02:2025 - Security Misconfiguration]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-2|7PK - Environment]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-731|OWASP Top Ten 2004 Category A10 - Insecure Configuration Management]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-963|SFP Secondary Cluster: Exposed Data]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]] — by Katrina Tsipenyuk, Brian Chess, Gary McGraw — https://samate.nist.gov/SSATTM_Content/papers/Seven%20Pernicious%20Kingdoms%20-%20Taxonomy%20of%20Sw%20Security%20Errors%20-%20Tsipenyuk%20-%20Chess%20-%20McGraw.pdf

## Notes

- **Other:** If an application uses SSL to guarantee confidential communication with client browsers, the application configuration should make it impossible to view any access controlled page without SSL. There are three common ways for SSL to be bypassed:

- A user manually enters URL and types "HTTP" rather than "HTTPS".
- Attackers intentionally send a user to an insecure URL.
- A programmer erroneously creates a relative link to a page in the application, which does not switch from HTTP to HTTPS. (This is particularly easy to do when the link moves between public and secured areas on a web site.)

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2011-03-29 — CWE Content Team — MITRE: updated Other_Notes
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Common_Consequences, Description
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Relationships, Weakness_Ordinalities
