---
_id: "CWE-58"
title: "Path Equivalence: Windows 8.3 Filename"
related:
  - "[[CWE-41|Improper Resolution of Path Equivalence]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Windows 8.3 Filename"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP16"
    entry_name: "Path Traversal"
references:
  - "[[REF-7|Writing Secure Code]]"
  - "[[REF-62|The Art of Software Security Assessment]]"
---

## Description

The product contains a protection mechanism that restricts access to a long filename on a Windows operating system, but it does not properly restrict access to the equivalent short "8.3" filename.

## Background Details

On later Windows operating systems, a file can have a "long name" and a short name that is compatible with older Windows file systems, with up to 8 characters in the filename and 3 characters for the extension. These "8.3" filenames, therefore, act as an alternate name for files with long names, so they are useful pathname equivalence manipulations.

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity

## Potential Mitigations

- **Phase:** System Configuration
  Disable Windows from supporting 8.3 filenames by editing the Windows registry. Preventing 8.3 filenames will not remove previously generated 8.3 filenames.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-41|Improper Resolution of Path Equivalence]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Operating Systems

- Class: Windows Undetermined prevalence

### Technologies

- Class: Not Technology-Specific Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-1999-0012
  Multiple web servers allow restriction bypass using 8.3 names instead of long names
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-0012

- **Reference:** CVE-2001-0795
  Source code disclosure using 8.3 file name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0795

- **Reference:** CVE-2005-0471
  Multi-Factor Vulnerability. Product generates temporary filenames using long filenames, which become predictable in 8.3 format.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0471

## Weakness Ordinalities

- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-981|SFP Secondary Cluster: Path Traversal]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-7|Writing Secure Code]] — by Michael Howard, David LeBlanc — https://www.microsoftpressstore.com/store/writing-secure-code-9780735617223
- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh

## Notes

- **Research Gap:** Probably under-studied.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Relationships, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated References, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, References
- 2018-03-27 — CWE Content Team — MITRE: updated References
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Background_Details, Description, Weakness_Ordinalities
