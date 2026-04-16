---
_id: "CWE-72"
title: "Improper Handling of Apple HFS+ Alternate Data Stream Path"
related:
  - "[[CWE-66|Improper Handling of File Names that Identify Virtual Resources]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
affected_resources: "File or Directory"
references:
  - "[[REF-578|NetSec Security Advisory: Multiple Vulnerabilities Resulting From Use Of Apple OSX HFS+]]"
---

## Description

The product does not properly handle special paths that may identify the data or resource fork of a file on the HFS+ file system.

## Extended Description

If the product chooses actions to take based on the file name, then if an attacker provides the data or resource fork, the product may take unexpected actions. Further, if the product intends to restrict access to a file, then an attacker might still be able to bypass intended access restrictions by requesting the data or resource fork for that file.

## Background Details

The Apple HFS+ file system permits files to have multiple data input streams, accessible through special paths. The Mac OS X operating system provides a way to access the different data input streams through special paths and as an extended attribute:

- Resource fork: file/..namedfork/rsrc, file/rsrc (deprecated), xattr:com.apple.ResourceFork

- Data fork: file/..namedfork/data (only versions prior to Mac OS X v10.5)

Additionally, on filesystems that lack native support for multiple streams, the resource fork and file metadata may be stored in a file with "._" prepended to the name.

Forks can also be accessed through non-portable APIs.

Forks inherit the file system access controls of the file they belong to.

Programs need to control access to these paths, if the processing of a file system object is dependent on the structure of its path.

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity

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

- Class: macOS Undetermined prevalence

## Functional Areas

- File Processing

## Demonstrative Examples

### Example 1

Consider a web server that uses the Apple
               HFS+ file system. It interprets FILE.cgi as processing
               instructions.

An adversary could request
			   "FILE.cgi/..namedfork/data" to prevent FILE.cgi from
			   being executed, instead disclosing the source code for
			   FILE.cgi. This might occur because the web server
			   invokes the default handler which may return the
			   contents of the file.

## Observed Examples

- **Reference:** CVE-2004-1084
  Server allows remote attackers to read files and resource fork content via HTTP requests to certain special file names related to multiple data streams in HFS+.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1084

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

- [[REF-578|NetSec Security Advisory: Multiple Vulnerabilities Resulting From Use Of Apple OSX HFS+]] — by NetSec — https://seclists.org/bugtraq/2005/Feb/309 — (URL validated: 2023-04-07)

## Notes

- **Theoretical:** This and similar problems exist because the same resource can have multiple identifiers that dictate which behavior can be performed on the resource.

- **Research Gap:** Under-studied

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2008-11-05 — David Remahl — Apple: clarified description, provided background details, and added demonstrative example
- 2008-11-24 — CWE Content Team — MITRE: updated Applicable_Platforms, Background_Details, Demonstrative_Examples, Description, Name, References
- 2009-05-27 — CWE Content Team — MITRE: updated Name
- 2009-10-29 — CWE Content Team — MITRE: updated Other_Notes, Theoretical_Notes
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, References, Relationships, Taxonomy_Mappings
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated References, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Demonstrative_Examples, Weakness_Ordinalities
