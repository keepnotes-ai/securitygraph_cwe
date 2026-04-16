---
_id: "CWE-69"
title: "Improper Handling of Windows ::DATA Alternate Data Stream"
related:
  - "[[CWE-66|Improper Handling of File Names that Identify Virtual Resources]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
affected_resources:
  - "System Process"
  - "File or Directory"
taxonomy_mappings:
  taxonomy_name: "PLOVER"
  entry_name: "Windows ::DATA alternate data stream"
related_attack_patterns:
  capec_id: "168"
references:
  - "[[REF-562|Windows NTFS Alternate Data Streams]]"
  - "[[REF-7|Writing Secure Code]]"
---

## Description

The product does not properly prevent access to, or detect usage of, alternate data streams (ADS).

## Extended Description

An attacker can use an ADS to hide information about a file (e.g. size, the name of the process) from a system or file browser tools such as Windows Explorer and 'dir' at the command line utility. Alternately, the attacker might be able to bypass intended access restrictions for the associated data fork.

## Background Details

Alternate data streams (ADS) were first implemented in the Windows NT operating system to provide compatibility between NTFS and the Macintosh Hierarchical File System (HFS). In HFS, data and resource forks are used to store information about a file. The data fork provides information about the contents of the file while the resource fork stores metadata such as file type.

## Common Consequences

- **Impact:** Bypass Protection Mechanism, Hide Activities, Other
  **Scope:** Access Control, Non-Repudiation, Other

## Detection Methods

- **Method:** Automated Analysis
  Software tools are capable of finding ADSs on your system.

## Potential Mitigations

- **Phase:** Implementation
  Ensure that the source code correctly parses the filename to read or write to the correct stream.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-66|Improper Handling of File Names that Identify Virtual Resources]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Operating Systems

- Class: Windows Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-1999-0278
  In IIS, remote attackers can obtain source code for ASP files by appending "::$DATA" to the URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-0278

- **Reference:** CVE-2000-0927
  Product does not properly record file sizes if they are stored in alternative data streams, which allows users to bypass quota restrictions.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0927

## Weakness Ordinalities

- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-904|SFP Primary Cluster: Malware]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-168

## References

- [[REF-562|Windows NTFS Alternate Data Streams]] — by Don Parker — https://seclists.org/basics/2005/Feb/312 — (URL validated: 2023-04-07)
- [[REF-7|Writing Secure Code]] — by Michael Howard, David LeBlanc — https://www.microsoftpressstore.com/store/writing-secure-code-9780735617223

## Notes

- **Theoretical:** This and similar problems exist because the same resource can have multiple identifiers that dictate which behavior can be performed on the resource.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Background_Details, Description, Relationships, Other_Notes, References, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2009-10-29 — CWE Content Team — MITRE: updated Other_Notes, Theoretical_Notes
- 2010-04-05 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2010-12-13 — CWE Content Team — MITRE: updated Name
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, References, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, References, Relationships
- 2018-03-27 — CWE Content Team — MITRE: updated References
- 2019-01-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated References, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Detection_Factors, Potential_Mitigations, Weakness_Ordinalities
