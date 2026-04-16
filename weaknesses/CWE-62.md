---
_id: "CWE-62"
title: "UNIX Hard Link"
related:
  - "[[CWE-59|Improper Link Resolution Before File Access ('Link Following')]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "UNIX hard link"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "FIO05-C"
    entry_name: "Identify files using multiple file attributes"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP18"
    entry_name: "Link in resource name resolution"
references:
  - "[[REF-62|The Art of Software Security Assessment]]"
---

## Description

The product, when opening a file or directory, does not sufficiently account for when the name is associated with a hard link to a target that is outside of the intended control sphere. This could allow an attacker to cause the product to operate on unauthorized files.

## Extended Description

Failure for a system to check for hard links can result in vulnerability to different types of attacks. For example, an attacker can escalate their privileges if a file used by a privileged program is replaced with a hard link to a sensitive file (e.g. /etc/passwd). When the process opens the file, the attacker can assume the privileges of that process.

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity

## Potential Mitigations

- **Phase:** Architecture and Design
  Follow the principle of least privilege when assigning access rights to entities in a software system.

  Denying access to a file can prevent an attacker from replacing that file with a link to a sensitive file. Ensure good compartmentalization in the system to provide protected areas that can be trusted.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-59|Improper Link Resolution Before File Access ('Link Following')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Operating Systems

- Class: Unix Undetermined prevalence

### Technologies

- Class: Not Technology-Specific Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-2001-1494
  Hard link attack, file overwrite; interesting because program checks against soft links
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1494

- **Reference:** CVE-2002-0793
  Hard link and possibly symbolic link following vulnerabilities in embedded operating system allow local users to overwrite arbitrary files.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0793

- **Reference:** CVE-2003-0578
  Server creates hard links and unlinks files as root, which allows local users to gain privileges by deleting and overwriting arbitrary files.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-0578

- **Reference:** CVE-1999-0783
  Operating system allows local users to conduct a denial of service by creating a hard link from a device special file to a file on an NFS file system.
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-0783

- **Reference:** CVE-2004-1603
  Web hosting manager follows hard links, which allows local users to read or modify arbitrary files.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1603

- **Reference:** CVE-2004-1901
  Package listing system allows local users to overwrite arbitrary files via a hard link attack on the lockfiles.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1901

- **Reference:** CVE-2005-0342
  The Finder in Mac OS X and earlier allows local users to overwrite arbitrary files and gain privileges by creating a hard link from the .DS_Store file to an arbitrary file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0342

- **Reference:** CVE-2005-1111
  Hard link race condition
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1111

- **Reference:** CVE-2021-21272
  "Zip Slip" vulnerability in Go-based Open Container Initiative (OCI) registries product allows writing arbitrary files outside intended directory via symbolic links or hard links in a gzipped tarball.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-21272

- **Reference:** CVE-2003-1366
  setuid root tool allows attackers to read secret data by replacing a temp file with a hard link to a sensitive file
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-1366

## Weakness Ordinalities

- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-743|CERT C Secure Coding Standard (2008) Chapter 10 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-877|CERT C++ Secure Coding Section 09 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-980|SFP Secondary Cluster: Link in Resource Name Resolution]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Relationships, Taxonomy_Mappings, Weakness_Ordinalities
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2008-11-24 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, References, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature, Observed_Examples, Relationships, Taxonomy_Mappings
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2022-04-28 — CWE Content Team — MITRE: updated Research_Gaps
- 2022-10-13 — CWE Content Team — MITRE: updated Observed_Examples
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2023-10-26 — CWE Content Team — MITRE: updated Observed_Examples
- 2024-07-16 — CWE Content Team — MITRE (4.15, 2024-07-16): updated Observed_Examples
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms
