---
_id: "CWE-13"
title: "ASP.NET Misconfiguration: Password in Configuration File"
related:
  - "[[CWE-260|Password in Configuration File]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  taxonomy_name: "7 Pernicious Kingdoms"
  entry_name: "ASP.NET Misconfiguration: Password in Configuration File"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
  - "[[REF-103|How To: Encrypt Configuration Sections in ASP.NET 2.0 Using DPAPI]]"
  - "[[REF-104|How To: Encrypt Configuration Sections in ASP.NET 2.0 Using RSA]]"
  - "[[REF-105|.NET Framework Developer's Guide - Securing Connection Strings]]"
---

## Description

Storing a plaintext password in a configuration file allows anyone who can read the file access to the password-protected resource making them an easy target for attackers.

## Common Consequences

- **Impact:** Gain Privileges or Assume Identity
  **Scope:** Access Control

## Potential Mitigations

- **Phase:** Implementation
  Credentials stored in configuration files should be encrypted, Use standard APIs and industry accepted algorithms to encrypt the credentials stored in configuration files.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-260|Password in Configuration File]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Architecture and Design

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Name: ASP.NET Undetermined prevalence

## Demonstrative Examples

### Example 1

The following example shows a portion of a configuration file for an ASP.Net application. This configuration file includes username and password information for a connection to a database, but the pair is stored in plaintext.

**Example Code (Bad, ASP.NET):**

```text
...
<connectionStrings><add name="ud_DEV" connectionString="connectDB=uDB; uid=db2admin; pwd=password; dbalias=uDB;" providerName="System.Data.Odbc" />

</connectionStrings>
...
```

Username and password information should not be included in a configuration file or a properties file in plaintext as this will allow anyone who can read the file access to the resource. If possible, encrypt this information.

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1349|OWASP Top Ten 2021 Category A05:2021 - Security Misconfiguration]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1396|Comprehensive Categorization: Access Control]]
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
- [[REF-103|How To: Encrypt Configuration Sections in ASP.NET 2.0 Using DPAPI]] — by Microsoft Corporation — https://learn.microsoft.com/en-us/previous-versions/msp-n-p/ff647398(v=pandp.10)?redirectedfrom=MSDN — (URL validated: 2023-04-07)
- [[REF-104|How To: Encrypt Configuration Sections in ASP.NET 2.0 Using RSA]] — by Microsoft Corporation — https://learn.microsoft.com/en-us/previous-versions/msp-n-p/ff650304(v=pandp.10)?redirectedfrom=MSDN — (URL validated: 2023-04-07)
- [[REF-105|.NET Framework Developer's Guide - Securing Connection Strings]] — by Microsoft Corporation — http://msdn.microsoft.com/en-us/library/89211k9b(VS.80).aspx

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated References, Demonstrative_Example, Potential_Mitigations, Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, References, Taxonomy_Mappings
- 2009-07-27 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2013-02-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Demonstrative_Examples, Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Relationships
- 2018-03-27 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships
- 2021-03-15 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated References, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Relationships, Weakness_Ordinalities
