---
_id: "CWE-11"
title: "ASP.NET Misconfiguration: Creating Debug Binary"
related:
  - "[[CWE-489|Active Debug Code]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  taxonomy_name: "7 Pernicious Kingdoms"
  entry_name: "ASP.NET Misconfiguration: Creating Debug Binary"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
  - "[[REF-1513|Creating an ASP.NET debug binary may reveal sensitive information]]"
---

## Description

Debugging messages help attackers learn about the system and plan a form of attack.

## Extended Description

ASP .NET applications can be configured to produce debug binaries. These binaries give detailed debugging messages and should not be used in production environments. Debug binaries are meant to be used in a development or testing environment and can pose a security risk if they are deployed to production.

## Background Details

The debug attribute of the <compilation> tag defines whether compiled binaries should include debugging information. The use of debug binaries causes an application to provide as much information about itself as possible to the user.

## Common Consequences

- **Impact:** Read Application Data
  **Scope:** Confidentiality
  Attackers can leverage the additional information they gain from debugging output to mount attacks targeted on the framework, database, or other resources used by the application.

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** System Configuration
  Avoid releasing debug binaries into the production environment. Change the debug mode to false when the application is deployed into production.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-489|Active Debug Code]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

- **Phase:** Build and Compilation

## Applicable Platforms

### Languages

- Name: ASP.NET Undetermined prevalence

## Demonstrative Examples

### Example 1

The file web.config contains the debug mode setting. Setting debug to "true" will let the browser display debugging information.

**Example Code (Bad, XML):**

```text
<?xml version="1.0" encoding="utf-8" ?>
<configuration><system.web><compilation
defaultLanguage="c#"
debug="true"
/>
...

</system.web>

</configuration>
```

Change the debug mode to false when the application is deployed into production.

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1349|OWASP Top Ten 2021 Category A05:2021 - Security Misconfiguration]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1412|Comprehensive Categorization: Poor Coding Practices]]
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
- [[REF-1513|Creating an ASP.NET debug binary may reveal sensitive information]] — by CodeQL — https://codeql.github.com/codeql-query-help/csharp/cs-web-debug-binary/ — (URL validated: 2025-12-07)

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Demonstrative_Example, Potential_Mitigations, Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2008-11-24 — CWE Content Team — MITRE: updated Description, Other_Notes
- 2009-07-27 — CWE Content Team — MITRE: updated Background_Details, Common_Consequences, Demonstrative_Examples, Description, Other_Notes
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-06-27 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2013-02-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships, Time_of_Introduction
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated Detection_Factors, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated References, Relationships, Weakness_Ordinalities
