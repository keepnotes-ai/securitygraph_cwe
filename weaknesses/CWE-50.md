---
_id: "CWE-50"
title: "Path Equivalence: '//multiple/leading/slash'"
related:
  - "[[CWE-41|Improper Resolution of Path Equivalence]]"
  - "[[CWE-161|Improper Neutralization of Multiple Leading Special Elements]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "//multiple/leading/slash ('multiple leading slash')"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP16"
    entry_name: "Path Traversal"
---

## Description

The product accepts path input in the form of multiple leading slash ('//multiple/leading/slash') without appropriate validation, which can lead to ambiguous path resolution and allow an attacker to traverse the file system to unintended locations or access arbitrary files.

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-41|Improper Resolution of Path Equivalence]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-161|Improper Neutralization of Multiple Leading Special Elements]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-2002-1483
  Read files with full pathname using multiple internal slash.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1483

- **Reference:** CVE-1999-1456
  Server allows remote attackers to read arbitrary files via a GET request with more than one leading / (slash) character in the filename.
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-1456

- **Reference:** CVE-2004-0578
  Server allows remote attackers to read arbitrary files via leading slash (//) characters in a URL request.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0578

- **Reference:** CVE-2002-0275
  Server allows remote attackers to bypass authentication and read restricted files via an extra / (slash) in the requested URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0275

- **Reference:** CVE-2004-1032
  Product allows local users to delete arbitrary files or create arbitrary empty files via a target filename with a large number of leading slash (/) characters.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1032

- **Reference:** CVE-2002-1238
  Server allows remote attackers to bypass access restrictions for files via an HTTP request with a sequence of multiple / (slash) characters such as http://www.example.com///file/.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1238

- **Reference:** CVE-2004-1878
  Product allows remote attackers to bypass authentication, obtain sensitive information, or gain access via a direct request to admin/user.pl preceded by // (double leading slash).
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1878

- **Reference:** CVE-2005-1365
  Server allows remote attackers to execute arbitrary commands via a URL with multiple leading "/" (slash) characters and ".." sequences.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1365

- **Reference:** CVE-2000-1050
  Access directory using multiple leading slash.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-1050

- **Reference:** CVE-2001-1072
  Bypass access restrictions via multiple leading slash, which causes a regular expression to fail.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1072

- **Reference:** CVE-2004-0235
  Archive extracts to arbitrary files using multiple leading slash in filenames in the archive.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0235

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

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Weakness_Ordinalities
