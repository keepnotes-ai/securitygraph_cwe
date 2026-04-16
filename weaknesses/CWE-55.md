---
_id: "CWE-55"
title: "Path Equivalence: '/./' (Single Dot Directory)"
related:
  - "[[CWE-41|Improper Resolution of Path Equivalence]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "/./ (single dot directory)"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP16"
    entry_name: "Path Traversal"
---

## Description

The product accepts path input in the form of single dot directory exploit ('/./') without appropriate validation, which can lead to ambiguous path resolution and allow an attacker to traverse the file system to unintended locations or access arbitrary files.

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity

## Potential Mitigations

- **Phase:** Implementation
  Inputs should be decoded and canonicalized to the application's current internal representation before being validated (CWE-180). Make sure that the application does not decode the same input twice (CWE-174). Such errors could be used to bypass allowlist validation schemes by introducing dangerous inputs after they have been checked.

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

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-2024-6091
  Chain: AI agent platform does not restrict pathnames containing internal "/./" sequences (CWE-55), leading to an incomplete denylist (CWE-184) that does not prevent OS command injection (CWE-78)
  **Link:** https://www.cve.org/CVERecord?id=CVE-2024-6091

- **Reference:** CVE-2000-0004
  Server allows remote attackers to read source code for executable files by inserting a . (dot) into the URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0004

- **Reference:** CVE-2002-0304
  Server allows remote attackers to read password-protected files via a /./ in the HTTP request.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0304

- **Reference:** CVE-1999-1083
  Possibly (could be a cleansing error)
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-1083

- **Reference:** CVE-2004-0815
  "/./////etc" cleansed to ".///etc" then "/etc"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0815

- **Reference:** CVE-2002-0112
  Server allows remote attackers to view password protected files via /./ in the URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0112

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
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2024-02-29 — CWE Content Team — MITRE (4.14, 2024-02-29): updated Observed_Examples
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Observed_Examples, Weakness_Ordinalities
