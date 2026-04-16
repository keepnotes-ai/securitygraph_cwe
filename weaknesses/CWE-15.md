---
_id: "CWE-15"
title: "External Control of System or Configuration Setting"
related:
  - "[[CWE-642|External Control of Critical State Data]]"
  - "[[CWE-610|Externally Controlled Reference to a Resource in Another Sphere]]"
  - "[[CWE-20|Improper Input Validation]]"
abstraction: "Base"
structure: "Simple"
status: "Incomplete"
taxonomy_mappings:
  -
    taxonomy_name: "7 Pernicious Kingdoms"
    entry_name: "Setting Manipulation"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP25"
    entry_name: "Tainted input to variable"
related_attack_patterns:
  -
    capec_id: "13"
  -
    capec_id: "146"
  -
    capec_id: "176"
  -
    capec_id: "203"
  -
    capec_id: "270"
  -
    capec_id: "271"
  -
    capec_id: "579"
  -
    capec_id: "69"
  -
    capec_id: "76"
  -
    capec_id: "77"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
---

## Description

One or more system settings or configuration elements can be externally controlled by a user.

## Extended Description

Allowing external control of system settings can disrupt service or cause an application to behave in unexpected, and potentially malicious ways.

## Common Consequences

- **Impact:** Varies by Context
  **Scope:** Other

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Architecture and Design
  Compartmentalize the system to have "safe" areas where trust boundaries can be unambiguously drawn. Do not allow sensitive data to go outside of the trust boundary and always be careful when interfacing with a compartment outside of the safe area.

  Ensure that appropriate compartmentalization is built into the system design, and the compartmentalization allows for and reinforces privilege separation functionality. Architects and designers should rely on the principle of least privilege to decide the appropriate time to use privileges and the time to drop privileges.

- **Phase:** Implementation, Architecture and Design
  Because setting manipulation covers a diverse set of functions, any attempt at illustrating it will inevitably be incomplete. Rather than searching for a tight-knit relationship between the functions addressed in the setting manipulation category, take a step back and consider the sorts of system values that an attacker should not be allowed to control.

- **Phase:** Implementation, Architecture and Design
  In general, do not allow user-provided or otherwise untrusted data to control sensitive values. The leverage that an attacker gains by controlling these values is not always immediately obvious, but do not underestimate the creativity of the attacker.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-642|External Control of Critical State Data]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-610|Externally Controlled Reference to a Resource in Another Sphere]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** ChildOf
  **Target:** [[CWE-20|Improper Input Validation]]
  **View:** [[CWE-700|Seven Pernicious Kingdoms]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation
  Setting manipulation vulnerabilities occur when an attacker can control values that govern the behavior of the system, manage specific resources, or in some way affect the functionality of the application.

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Technologies

- Class: Not Technology-Specific Undetermined prevalence
- Class: ICS/OT Undetermined prevalence

## Demonstrative Examples

### Example 1

The following C code accepts a number as one of its command line parameters and sets it as the host ID of the current machine.

**Example Code (Bad, C):**

```text
...
sethostid(argv[1]);
...
```

Although a process must be privileged to successfully invoke sethostid(), unprivileged users may be able to invoke the program. The code in this example allows user input to directly control the value of a system setting. If an attacker provides a malicious value for host ID, the attacker can misidentify the affected machine on the network or cause other unintended behavior.

### Example 2

The following Java code snippet reads a string from an HttpServletRequest and sets it as the active catalog for a database Connection.

**Example Code (Bad, Java):**

```text
...
conn.setCatalog(request.getParameter("catalog"));
...
```

In this example, an attacker could cause an error by providing a nonexistent catalog name or connect to an unauthorized portion of the database.

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1011|Authorize Actors]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1349|OWASP Top Ten 2021 Category A05:2021 - Security Misconfiguration]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1368|ICS Dependencies (& Architecture): External Digital Systems]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1403|Comprehensive Categorization: Exposed Resource]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1437|OWASP Top Ten 2025 Category A02:2025 - Security Misconfiguration]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-371|State Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-994|SFP Secondary Cluster: Tainted Input to Variable]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-13
- CAPEC-146
- CAPEC-176
- CAPEC-203
- CAPEC-270
- CAPEC-271
- CAPEC-579
- CAPEC-69
- CAPEC-76
- CAPEC-77

## References

- [[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]] — by Katrina Tsipenyuk, Brian Chess, Gary McGraw — https://samate.nist.gov/SSATTM_Content/papers/Seven%20Pernicious%20Kingdoms%20-%20Taxonomy%20of%20Sw%20Security%20Errors%20-%20Tsipenyuk%20-%20Chess%20-%20McGraw.pdf

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2009-01-12 — CWE Content Team — MITRE: updated Relationships
- 2009-05-27 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2009-10-29 — CWE Content Team — MITRE: updated Modes_of_Introduction, Other_Notes
- 2010-04-05 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences, Relationships, Taxonomy_Mappings
- 2011-06-27 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-02-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-01-19 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Modes_of_Introduction, Relationships
- 2019-01-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2019-06-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships
- 2020-12-10 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Applicable_Platforms, Related_Attack_Patterns, Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated Detection_Factors, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Relationships, Weakness_Ordinalities
