---
_id: "CWE-9"
title: "J2EE Misconfiguration: Weak Access Permissions for EJB Methods"
related:
  - "[[CWE-266|Incorrect Privilege Assignment]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  taxonomy_name: "7 Pernicious Kingdoms"
  entry_name: "J2EE Misconfiguration: Weak Access Permissions"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
---

## Description

If elevated access rights are assigned to EJB methods, then an attacker can take advantage of the permissions to exploit the product.

## Extended Description

If the EJB deployment descriptor contains one or more method permissions that grant access to the special ANYONE role, it indicates that access control for the application has not been fully thought through or that the application is structured in such a way that reasonable access control restrictions are impossible.

## Common Consequences

- **Impact:** Other
  **Scope:** Other

## Potential Mitigations

- **Phase:** Architecture and Design, System Configuration
  Follow the principle of least privilege when assigning access rights to EJB methods. Permission to invoke EJB methods should not be granted to the ANYONE role.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-266|Incorrect Privilege Assignment]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Architecture and Design

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Name: Java Undetermined prevalence

## Demonstrative Examples

### Example 1

The following deployment descriptor grants ANYONE permission to invoke the Employee EJB's method named getSalary().

**Example Code (Bad, XML):**

```text
<ejb-jar>...
<assembly-descriptor><method-permission><role-name>ANYONE</role-name>
<method>
<ejb-name>Employee</ejb-name>
<method-name>getSalary</method-name>

</method-permission>

</assembly-descriptor>
...

</ejb-jar>
```

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1396|Comprehensive Categorization: Access Control]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-2|7PK - Environment]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-723|OWASP Top Ten 2004 Category A2 - Broken Access Control]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-731|OWASP Top Ten 2004 Category A10 - Insecure Configuration Management]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-901|SFP Primary Cluster: Privilege]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]] — by Katrina Tsipenyuk, Brian Chess, Gary McGraw — https://samate.nist.gov/SSATTM_Content/papers/Seven%20Pernicious%20Kingdoms%20-%20Taxonomy%20of%20Sw%20Security%20Errors%20-%20Tsipenyuk%20-%20Chess%20-%20McGraw.pdf

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2009-03-10 — CWE Content Team — MITRE: updated Relationships
- 2009-07-27 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-06-23 — CWE Content Team — MITRE: updated Description, Other_Notes
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Weakness_Ordinalities
