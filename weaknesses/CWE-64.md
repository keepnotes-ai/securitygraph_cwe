---
_id: "CWE-64"
title: "Windows Shortcut Following (.LNK)"
related:
  - "[[CWE-59|Improper Link Resolution Before File Access ('Link Following')]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
likelihood_of_exploit: "Low"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Windows Shortcut Following (.LNK)"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "FIO05-C"
    entry_name: "Identify files using multiple file attributes"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP18"
    entry_name: "Link in resource name resolution"
---

## Description

The product, when opening a file or directory, does not sufficiently handle when the file is a Windows shortcut (.LNK) whose target is outside of the intended control sphere. This could allow an attacker to cause the product to operate on unauthorized files.

## Alternate Terms

- **Term:** Windows symbolic link following

- **Term:** symlink

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity
  The shortcut (file with the .lnk extension) can permit an attacker to read/write a file that they originally did not have permissions to access.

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

- **Phase:** Operation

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

- **Reference:** CVE-2019-19793
  network access control service executes program with high privileges and allows symlink to invoke another executable or perform DLL injection.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2019-19793

- **Reference:** CVE-2000-0342
  Mail client allows remote attackers to bypass the user warning for executable attachments such as .exe, .com, and .bat by using a .lnk file that refers to the attachment, aka "Stealth Attachment."
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0342

- **Reference:** CVE-2001-1042
  FTP server allows remote attackers to read arbitrary files and directories by uploading a .lnk (link) file that points to the target file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1042

- **Reference:** CVE-2001-1043
  FTP server allows remote attackers to read arbitrary files and directories by uploading a .lnk (link) file that points to the target file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1043

- **Reference:** CVE-2005-0587
  Browser allows remote malicious web sites to overwrite arbitrary files by tricking the user into downloading a .LNK (link) file twice, which overwrites the file that was referenced in the first .LNK file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0587

- **Reference:** CVE-2001-1386
  ".LNK." - .LNK with trailing dot
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1386

- **Reference:** CVE-2003-1233
  Rootkits can bypass file access restrictions to Windows kernel directories using NtCreateSymbolicLinkObject function to create symbolic link
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-1233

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

## Notes

- **Research Gap:** Under-studied. Windows .LNK files are more "portable" than Unix symlinks and have been used in remote exploits. Some Windows API's will access LNK's as if they are regular files, so one would expect that they would be reported more frequently.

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
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature, Likelihood_of_Exploit, Relationships, Taxonomy_Mappings
- 2019-01-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2019-06-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2022-06-28 — CWE Content Team — MITRE: updated Observed_Examples
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Common_Consequences, Description
