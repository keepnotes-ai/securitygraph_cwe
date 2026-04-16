---
_id: "CWE-12"
title: "ASP.NET Misconfiguration: Missing Custom Error Page"
related:
  - "[[CWE-756|Missing Custom Error Page]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  taxonomy_name: "7 Pernicious Kingdoms"
  entry_name: "ASP.NET Misconfiguration: Missing Custom Error Handling"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
  - "[[REF-65|19 Deadly Sins of Software Security]]"
  - "[[REF-66|ASP.NET Misconfiguration: Missing Custom Error Handling]]"
---

## Description

An ASP .NET application must enable custom error pages in order to prevent attackers from mining information from the framework's built-in responses.

## Background Details

The mode attribute of the <customErrors> tag defines whether custom or default error pages are used.

## Common Consequences

- **Impact:** Read Application Data
  **Scope:** Confidentiality
  Default error pages gives detailed information about the error that occurred, and should not be used in production environments. Attackers can leverage the additional information provided by a default error page to mount attacks targeted on the framework, database, or other resources used by the application.

## Potential Mitigations

- **Phase:** System Configuration
  Handle exceptions appropriately in source code. ASP .NET applications should be configured to use custom error pages instead of the framework default page.

- **Phase:** Architecture and Design
  Do not attempt to process an error or attempt to mask it.

- **Phase:** Implementation
  Verify return values are correct and do not supply sensitive information about the system.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-756|Missing Custom Error Page]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

- **Phase:** Operation

## Applicable Platforms

### Languages

- Name: ASP.NET Undetermined prevalence

## Demonstrative Examples

### Example 1

The mode attribute of the <customErrors> tag in the Web.config file defines whether custom or default error pages are used.

**Example Code (Bad, ASP.NET):**

```text
<customErrors mode="Off" />
```

**Example Code (Good, ASP.NET):**

```text
<customErrors mode="RemoteOnly" />
```

**Example Code (Good, ASP.NET):**

```text
<customErrors mode="On" defaultRedirect="YourErrorPage.htm" />
```

In the following insecure ASP.NET application setting, custom error message mode is turned off. An ASP.NET error message with detailed stack trace and platform versions will be returned.

A more secure setting is to set the custom error message mode for remote users only. No defaultRedirect error page is specified. The local user on the web server will see a detailed stack trace. For remote users, an ASP.NET error message with the server customError configuration setting and the platform version will be returned.

Another secure option is to set the mode attribute of the <customErrors> tag to use a custom page as follows:

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1405|Comprehensive Categorization: Improper Check or Handling of Exceptional Conditions]]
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
- [[REF-65|19 Deadly Sins of Software Security]] — by M. Howard, D. LeBlanc, J. Viega
- [[REF-66|ASP.NET Misconfiguration: Missing Custom Error Handling]] — by OWASP, Fortify Software — https://www.owasp.org/index.php/ASP.NET_Misconfiguration:_Missing_Custom_Error_Handling

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated References, Demonstrative_Example, Potential_Mitigations, Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, References, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Relationships
- 2008-11-24 — CWE Content Team — MITRE: updated Common_Consequences, Other_Notes, Potential_Mitigations
- 2009-03-10 — CWE Content Team — MITRE: updated Name, Relationships
- 2009-07-27 — CWE Content Team — MITRE: updated Background_Details, Common_Consequences, Other_Notes
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-06-27 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Demonstrative_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-02-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Demonstrative_Examples, Potential_Mitigations, References, Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Weakness_Ordinalities
