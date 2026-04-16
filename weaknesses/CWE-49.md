---
_id: "CWE-49"
title: "Path Equivalence: 'filename/' (Trailing Slash)"
related:
  - "[[CWE-41|Improper Resolution of Path Equivalence]]"
  - "[[CWE-162|Improper Neutralization of Trailing Special Elements]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "filedir/ (trailing slash, trailing /)"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP16"
    entry_name: "Path Traversal"
---

## Description

The product accepts path input in the form of trailing slash ('filedir/') without appropriate validation, which can lead to ambiguous path resolution and allow an attacker to traverse the file system to unintended locations or access arbitrary files.

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-41|Improper Resolution of Path Equivalence]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-162|Improper Neutralization of Trailing Special Elements]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Implementation

- **Phase:** Operation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Technologies

- Class: Not Technology-Specific Undetermined prevalence
- Class: Web Based Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-2002-0253
  Overlaps infoleak
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0253

- **Reference:** CVE-2001-0446
  Application server allows remote attackers to read source code for .jsp files by appending a / to the requested URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0446

- **Reference:** CVE-2004-0334
  Bypass Basic Authentication for files using trailing "/"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0334

- **Reference:** CVE-2001-0893
  Read sensitive files with trailing "/"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0893

- **Reference:** CVE-2001-0892
  Web server allows remote attackers to view sensitive files under the document root (such as .htpasswd) via a GET request with a trailing /.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0892

- **Reference:** CVE-2004-1814
  Directory traversal vulnerability in server allows remote attackers to read protected files via .. (dot dot) sequences in an HTTP request.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1814

## Weakness Ordinalities

- Primary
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
- 2008-11-24 — CWE Content Team — MITRE: updated Observed_Examples
- 2010-12-13 — CWE Content Team — MITRE: updated Observed_Examples
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2023-10-26 — CWE Content Team — MITRE: updated Observed_Examples
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Weakness_Ordinalities
