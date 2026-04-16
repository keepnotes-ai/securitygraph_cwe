---
_id: "CWE-59"
title: "Improper Link Resolution Before File Access ('Link Following')"
related:
  - "[[CWE-706|Use of Incorrectly-Resolved Name or Reference]]"
  - "[[CWE-706|Use of Incorrectly-Resolved Name or Reference]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
likelihood_of_exploit: "Medium"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Link Following"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "FIO02-C"
    entry_name: "Canonicalize path names originating from untrusted sources"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "POS01-C"
    entry_name: "Check for the existence of links when dealing with files"
  -
    taxonomy_name: "SEI CERT Perl Coding Standard"
    entry_id: "FIO01-PL"
    entry_name: "Do not operate on files that can be modified by untrusted users"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP18"
    entry_name: "Link in resource name resolution"
related_attack_patterns:
  -
    capec_id: "132"
  -
    capec_id: "17"
  -
    capec_id: "35"
  -
    capec_id: "76"
references:
  - "[[REF-62|The Art of Software Security Assessment]]"
  - "[[REF-1282|Zip Slip Vulnerability]]"
  - "[[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]]"
---

## Description

The product attempts to access a file based on the filename, but it does not properly prevent that filename from identifying a link or shortcut that resolves to an unintended resource.

## Background Details

Soft links are a UNIX term that is synonymous with simple shortcuts on Windows-based platforms.

## Alternate Terms

- **Term:** insecure temporary file
  Some people use the phrase "insecure temporary file" when referring to a link following weakness, but other weaknesses can produce insecure temporary files without any symlink involvement at all.

- **Term:** Zip Slip
  "Zip slip" is an attack that uses file archives (e.g., ZIP, tar, rar, etc.) that contain filenames with path traversal sequences that cause the files to be written outside of the directory under which the archive is expected to be extracted [REF-1282]. It is most commonly used for relative path traversal (CWE-23) and link following (CWE-59).

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories, Bypass Protection Mechanism
  **Scope:** Confidentiality, Integrity, Access Control
  An attacker may be able to traverse the file system to unintended locations and read or overwrite the contents of unexpected files. If the files are used for a security mechanism then an attacker may be able to bypass the mechanism.

- **Impact:** Execute Unauthorized Code or Commands
  **Scope:** Other
  Windows simple shortcuts, sometimes referred to as soft links, can be exploited remotely since a ".LNK" file can be uploaded like a normal file. This can enable remote execution.

## Detection Methods

- **Method:** Automated Static Analysis - Binary or Bytecode
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Bytecode Weakness Analysis - including disassembler + source code weakness analysis
  **Effectiveness:** SOAR Partial

- **Method:** Manual Static Analysis - Binary or Bytecode
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Binary / Bytecode disassembler - then use manual analysis for vulnerabilities & anomalies
  **Effectiveness:** SOAR Partial

- **Method:** Dynamic Analysis with Automated Results Interpretation
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Web Application Scanner
  - Web Services Scanner
  - Database Scanners
  **Effectiveness:** SOAR Partial

- **Method:** Dynamic Analysis with Manual Results Interpretation
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Fuzz Tester
  - Framework-based Fuzzer
  **Effectiveness:** SOAR Partial

- **Method:** Manual Static Analysis - Source Code
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Focused Manual Spotcheck - Focused manual analysis of source
  - Manual Source Code Review (not inspections)
  **Effectiveness:** High

- **Method:** Automated Static Analysis - Source Code
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Source code Weakness Analyzer
  - Context-configured Source Code Weakness Analyzer
  **Effectiveness:** SOAR Partial

- **Method:** Architecture or Design Review
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Formal Methods / Correct-By-Construction

  Cost effective for partial coverage:

  - Inspection (IEEE 1028 standard) (can apply to requirements, design, source code, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Architecture and Design
  Follow the principle of least privilege when assigning access rights to entities in a software system.

  Denying access to a file can prevent an attacker from replacing that file with a link to a sensitive file. Ensure good compartmentalization in the system to provide protected areas that can be trusted.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-706|Use of Incorrectly-Resolved Name or Reference]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-706|Use of Incorrectly-Resolved Name or Reference]]
  **View:** [[CWE-1003|Weaknesses for Simplified Mapping of Published Vulnerabilities]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Operating Systems

- Class: Windows Sometimes prevalence
- Class: Unix Often prevalence

### Technologies

- Class: Not Technology-Specific Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-1999-1386
  Some versions of Perl follow symbolic links when running with the -e option, which allows local users to overwrite arbitrary files via a symlink attack.
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-1386

- **Reference:** CVE-2000-1178
  Text editor follows symbolic links when creating a rescue copy during an abnormal exit, which allows local users to overwrite the files of other users.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-1178

- **Reference:** CVE-2004-0217
  Antivirus update allows local users to create or append to arbitrary files via a symlink attack on a logfile.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0217

- **Reference:** CVE-2003-0517
  Symlink attack allows local users to overwrite files.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-0517

- **Reference:** CVE-2004-0689
  Window manager does not properly handle when certain symbolic links point to "stale" locations, which could allow local users to create or truncate arbitrary files.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0689

- **Reference:** CVE-2005-1879
  Second-order symlink vulnerabilities
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1879

- **Reference:** CVE-2005-1880
  Second-order symlink vulnerabilities
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1880

- **Reference:** CVE-2005-1916
  Symlink in Python program
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1916

- **Reference:** CVE-2000-0972
  Setuid product allows file reading by replacing a file being edited with a symlink to the targeted file, leaking the result in error messages when parsing fails.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0972

- **Reference:** CVE-2005-0824
  Signal causes a dump that follows symlinks.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0824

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

- **Reference:** CVE-2005-1111
  Hard link race condition
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1111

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

- **Reference:** CVE-2002-0725
  File system allows local attackers to hide file usage activities via a hard link to the target file, which causes the link to be recorded in the audit trail instead of the target file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0725

- **Reference:** CVE-2003-0844
  Web server plugin allows local users to overwrite arbitrary files via a symlink attack on predictable temporary filenames.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-0844

- **Reference:** CVE-2015-3629
  A Libcontainer used in Docker Engine allows local users to escape containerization and write to an arbitrary file on the host system via a symlink attack in an image when respawning a container.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2015-3629

- **Reference:** CVE-2021-21272
  "Zip Slip" vulnerability in Go-based Open Container Initiative (OCI) registries product allows writing arbitrary files outside intended directory via symbolic links or hard links in a gzipped tarball.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-21272

- **Reference:** CVE-2020-27833
  "Zip Slip" vulnerability in container management product allows writing arbitrary files outside intended directory via a container image (.tar format) with filenames that are symbolic links that point to other files within the same tar file; however, the files being pointed to can also be symbolic links to destinations outside the intended directory, bypassing the initial check.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-27833

## Weakness Ordinalities

- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1185|SEI CERT Perl Coding Standard - Guidelines 07. File Input and Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1219|File Handling Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1345|OWASP Top Ten 2021 Category A01:2021 - Broken Access Control]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1436|OWASP Top Ten 2025 Category A01:2025 - Broken Access Control]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-743|CERT C Secure Coding Standard (2008) Chapter 10 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-748|CERT C Secure Coding Standard (2008) Appendix - POSIX (POS)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-808|2010 Top 25 - Weaknesses On the Cusp]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-877|CERT C++ Secure Coding Section 09 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-980|SFP Secondary Cluster: Link in Resource Name Resolution]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-635|Weaknesses Originally Used by NVD from 2008 to 2016]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-132
- CAPEC-17
- CAPEC-35
- CAPEC-76

## References

- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh
- [[REF-1282|Zip Slip Vulnerability]] — by Snyk — https://security.snyk.io/research/zip-slip-vulnerability
- [[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]] — by Gregory Larsen, E. Kenneth Hong Fong, David A. Wheeler, Rama S. Moorthy — https://www.ida.org/-/media/feature/publications/s/st/stateoftheart-resources-soar-for-software-vulnerability-detection-test-and-evaluation/p-5061.ashx — (URL validated: 2025-09-05)

## Notes

- **Theoretical:** Link following vulnerabilities are Multi-factor Vulnerabilities (MFV). They are the combination of multiple elements: file or directory permissions, filename predictability, race conditions, and in some cases, a design limitation in which there is no mechanism for performing atomic file creation operations.

Some potential factors are race conditions, permissions, and predictability.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Alternate_Terms, Applicable_Platforms, Relationships, Other_Notes, Relationship_Notes, Taxonomy_Mappings, Weakness_Ordinalities
- 2008-11-24 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2009-01-12 — CWE Content Team — MITRE: updated Relationships
- 2009-05-27 — CWE Content Team — MITRE: updated Description, Name
- 2009-10-29 — CWE Content Team — MITRE: updated Background_Details, Other_Notes
- 2010-02-16 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2010-04-05 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Observed_Examples, References, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-06-23 — CWE Content Team — MITRE: updated Common_Consequences, Other_Notes
- 2014-07-30 — CWE Content Team — MITRE: updated Detection_Factors, Relationships, Taxonomy_Mappings
- 2015-12-07 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Affected_Resources, Applicable_Platforms, Causal_Nature, Common_Consequences, Functional_Areas, Likelihood_of_Exploit, Modes_of_Introduction, Relationships, Taxonomy_Mappings
- 2019-01-03 — CWE Content Team — MITRE: updated Taxonomy_Mappings
- 2019-06-20 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2021-03-15 — CWE Content Team — MITRE: updated Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2022-04-28 — CWE Content Team — MITRE: updated Research_Gaps
- 2022-06-28 — CWE Content Team — MITRE: updated Relationships
- 2022-10-13 — CWE Content Team — MITRE: updated Alternate_Terms, Background_Details, Observed_Examples, References, Relationship_Notes, Theoretical_Notes
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Detection_Factors, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Relationships
