---
_id: "CWE-61"
title: "UNIX Symbolic Link (Symlink) Following"
related:
  - "[[CWE-59|Improper Link Resolution Before File Access ('Link Following')]]"
  - "[[CWE-362|Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition')]]"
  - "[[CWE-340|Generation of Predictable Numbers or Identifiers]]"
  - "[[CWE-386|Symbolic Name not Mapping to Correct Object]]"
  - "[[CWE-732|Incorrect Permission Assignment for Critical Resource]]"
abstraction: "Compound"
structure: "Composite"
status: "Incomplete"
likelihood_of_exploit: "High"
affected_resources: "File or Directory"
taxonomy_mappings:
  taxonomy_name: "PLOVER"
  entry_name: "UNIX symbolic link following"
related_attack_patterns:
  capec_id: "27"
references:
  - "[[REF-493|Second-Order Symlink Vulnerabilities]]"
  - "[[REF-494|Crafting Symlinks for Fun and Profit]]"
  - "[[REF-62|The Art of Software Security Assessment]]"
---

## Description

The product, when opening a file or directory, does not sufficiently account for when the file is a symbolic link that resolves to a target outside of the intended control sphere. This could allow an attacker to cause the product to operate on unauthorized files.

## Extended Description

A product that allows UNIX symbolic links (symlink) as part of paths whether in internal code or through user input can allow an attacker to spoof the symbolic link and traverse the file system to unintended locations or access arbitrary files. The symbolic link can permit an attacker to read/write/corrupt a file that they originally did not have permissions to access.

## Alternate Terms

- **Term:** Symlink following

- **Term:** symlink vulnerability

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)

## Potential Mitigations

- **Phase:** Implementation
  Symbolic link attacks often occur when a program creates a tmp directory that stores files/links. Access to the directory should be restricted to the program as to prevent attackers from manipulating the files.

- **Phase:** Architecture and Design
  Follow the principle of least privilege when assigning access rights to entities in a software system.

  Denying access to a file can prevent an attacker from replacing that file with a link to a sensitive file. Ensure good compartmentalization in the system to provide protected areas that can be trusted.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-59|Improper Link Resolution Before File Access ('Link Following')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** Requires
  **Target:** [[CWE-362|Concurrent Execution using Shared Resource with Improper Synchronization ('Race Condition')]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** Requires
  **Target:** [[CWE-340|Generation of Predictable Numbers or Identifiers]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** Requires
  **Target:** [[CWE-386|Symbolic Name not Mapping to Correct Object]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** Requires
  **Target:** [[CWE-732|Incorrect Permission Assignment for Critical Resource]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Implementation
  These are typically reported for temporary files or privileged programs.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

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
  Possible interesting example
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

- **Reference:** CVE-2015-3629
  A Libcontainer used in Docker Engine allows local users to escape containerization and write to an arbitrary file on the host system via a symlink attack in an image when respawning a container.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2015-3629

- **Reference:** CVE-2020-26277
  In a MySQL database deployment tool, users may craft a maliciously packaged tarball that contains symlinks to files external to the target and once unpacked, will execute.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-26277

- **Reference:** CVE-2021-21272
  "Zip Slip" vulnerability in Go-based Open Container Initiative (OCI) registries product allows writing arbitrary files outside intended directory via symbolic links or hard links in a gzipped tarball.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-21272

## Weakness Ordinalities

- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1436|OWASP Top Ten 2025 Category A01:2025 - Broken Access Control]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Other

**Rationale:** This is a well-known Composite of multiple weaknesses that must all occur simultaneously, although it is attack-oriented in nature.

**Comments:** While attack-oriented composites are supported in CWE, they have not been a focus of research. There is a chance that future research or CWE scope clarifications will change or deprecate them. Perform root-cause analysis to determine which weaknesses allow symlink following to occur, and map to those weaknesses. For example, predictable file names might be intended functionality, but creation in a directory with insecure permissions might not.

## Related Attack Patterns

- CAPEC-27

## References

- [[REF-493|Second-Order Symlink Vulnerabilities]] — by Steve Christey — https://seclists.org/bugtraq/2005/Jun/44 — (URL validated: 2023-04-07)
- [[REF-494|Crafting Symlinks for Fun and Profit]] — by Shaun Colley — https://web.archive.org/web/20040502153535/http://www.infosecwriters.com/texts.php?op=display&id=159 — (URL validated: 2025-07-29)
- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh

## Notes

- **Research Gap:** Symlink vulnerabilities are regularly found in C and shell programs, but all programming languages can have this problem. Even shell programs are probably under-reported.

"Second-order symlink vulnerabilities" may exist in programs that invoke other programs that follow symlinks. They are rarely reported but are likely to be fairly common when process invocation is used [REF-493].

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Observed_Example, Other_Notes, Research_Gaps, Taxonomy_Mappings, Weakness_Ordinalities
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2009-07-27 — CWE Content Team — MITRE: updated Observed_Examples
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, References
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-06-23 — CWE Content Team — MITRE: updated Modes_of_Introduction, Other_Notes
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature, Likelihood_of_Exploit, References, Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2022-04-28 — CWE Content Team — MITRE: updated Research_Gaps
- 2022-10-13 — CWE Content Team — MITRE: updated Observed_Examples
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated References, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Detection_Factors, Relationships
