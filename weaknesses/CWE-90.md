---
_id: "CWE-90"
title: "Improper Neutralization of Special Elements used in an LDAP Query ('LDAP Injection')"
related:
  - "[[CWE-943|Improper Neutralization of Special Elements in Data Query Logic]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "LDAP injection"
  -
    taxonomy_name: "OWASP Top Ten 2007"
    entry_id: "A2"
    entry_name: "Injection Flaws"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "WASC"
    entry_id: "29"
    entry_name: "LDAP Injection"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted input to command"
related_attack_patterns:
  capec_id: "136"
references:
  - "[[REF-879|Web Applications and LDAP Injection]]"
---

## Description

The product constructs all or part of an LDAP query using externally-influenced input from an upstream component, but it does not neutralize or incorrectly neutralizes special elements that could modify the intended LDAP query when it is sent to a downstream component.

## Common Consequences

- **Impact:** Execute Unauthorized Code or Commands, Read Application Data, Modify Application Data
  **Scope:** Confidentiality, Integrity, Availability
  An attacker could include input that changes the LDAP query which allows unintended commands or code to be executed, allows sensitive data to be read or modified or causes other unintended behavior.

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, denylists can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-943|Improper Neutralization of Special Elements in Data Query Logic]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Technologies

- Name: Database Server Undetermined prevalence

## Demonstrative Examples

### Example 1

The code below constructs an LDAP query using user input address data:

**Example Code (Bad, Java):**

```text
context = new InitialDirContext(env);
String searchFilter = "StreetAddress=" + address;
NamingEnumeration answer = context.search(searchBase, searchFilter, searchCtls);
```

Because the code fails to neutralize the address string used to construct the query, an attacker can supply an address that includes additional LDAP queries.

## Observed Examples

- **Reference:** CVE-2021-41232
  Chain: authentication routine in Go-based agile development product does not escape user name (CWE-116), allowing LDAP injection (CWE-90)
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-41232

- **Reference:** CVE-2005-2301
  Server does not properly escape LDAP queries, which allows remote attackers to cause a DoS and possibly conduct an LDAP injection attack.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-2301

## Weakness Ordinalities

- Primary
- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1027|OWASP Top Ten 2017 Category A1 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1308|CISQ Quality Measures - Security]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-137|Data Neutralization Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-713|OWASP Top Ten 2007 Category A2 - Injection Flaws]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-810|OWASP Top Ten 2010 Category A1 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-929|OWASP Top Ten 2013 Category A1 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1340|CISQ Data Protection Measures]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-136

## References

- [[REF-879|Web Applications and LDAP Injection]] — by SPI Dynamics

## Notes

- **Relationship:** Factors: resultant to special character mismanagement, MAID, or denylist/allowlist problems. Can be primary to authentication and verification errors.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Sean Eidemiller — Cigital: added/updated demonstrative examples
- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Relationships, Other_Notes, Taxonomy_Mappings
- 2009-05-27 — CWE Content Team — MITRE: updated Name
- 2009-10-29 — CWE Content Team — MITRE: updated Other_Notes, Relationship_Notes
- 2010-02-16 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2010-06-21 — CWE Content Team — MITRE: updated Demonstrative_Examples, Description, Name, Potential_Mitigations, Relationships
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Observed_Examples, Related_Attack_Patterns, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Demonstrative_Examples, Potential_Mitigations
- 2014-06-23 — CWE Content Team — MITRE: updated Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2015-12-07 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Modes_of_Introduction, Relationships
- 2018-03-27 — CWE Content Team — MITRE: updated Relationships
- 2019-06-20 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationship_Notes
- 2020-08-20 — CWE Content Team — MITRE: updated Relationships
- 2020-12-10 — CWE Content Team — MITRE: updated Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2022-04-28 — CWE Content Team — MITRE: updated Research_Gaps
- 2022-10-13 — CWE Content Team — MITRE: updated Observed_Examples
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Detection_Factors, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2024-02-29 — CWE Content Team — MITRE (4.14, 2024-02-29): updated Demonstrative_Examples
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Relationships, Weakness_Ordinalities
