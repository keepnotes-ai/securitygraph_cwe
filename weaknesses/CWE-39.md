---
_id: "CWE-39"
title: "Path Traversal: 'C:dirname'"
related:
  - "[[CWE-36|Absolute Path Traversal]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "'C:dirname' or C: (Windows volume or 'drive letter')"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "FIO05-C"
    entry_name: "Identify files using multiple file attributes"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP16"
    entry_name: "Path Traversal"
---

## Description

The product accepts input that contains a drive letter or Windows volume letter ('C:dirname') that potentially redirects access to an unintended location or arbitrary file.

## Common Consequences

- **Impact:** Execute Unauthorized Code or Commands
  **Scope:** Integrity, Confidentiality, Availability
  The attacker may be able to create or overwrite critical files that are used to execute code, such as programs or libraries.

- **Impact:** Modify Files or Directories
  **Scope:** Integrity
  The attacker may be able to overwrite or create critical files, such as programs, libraries, or important data. If the targeted file is used for a security mechanism, then the attacker may be able to bypass that mechanism. For example, appending a new account at the end of a password file may allow an attacker to bypass authentication.

- **Impact:** Read Files or Directories
  **Scope:** Confidentiality
  The attacker may be able read the contents of unexpected files and expose sensitive data. If the targeted file is used for a security mechanism, then the attacker may be able to bypass that mechanism. For example, by reading a password file, the attacker could conduct brute force password guessing attacks in order to break into an account on the system.

- **Impact:** DoS: Crash, Exit, or Restart
  **Scope:** Availability
  The attacker may be able to overwrite, delete, or corrupt unexpected critical files such as programs, libraries, or important data. This may prevent the software from working at all and in the case of a protection mechanisms such as authentication, it has the potential to lockout every user of the software.

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)

## Potential Mitigations

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, denylists can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.

  When validating filenames, use stringent allowlists that limit the character set to be used. If feasible, only allow a single "." character in the filename to avoid weaknesses such as CWE-23, and exclude directory separators such as "/" to avoid CWE-36. Use a list of allowable file extensions, which will help to avoid CWE-434.

  Do not rely exclusively on a filtering mechanism that removes potentially dangerous characters. This is equivalent to a denylist, which may be incomplete (CWE-184). For example, filtering "/" is insufficient protection if the filesystem also supports the use of "\" as a directory separator. Another possible error could occur when the filtering is applied in a way that still produces dangerous data (CWE-182). For example, if "../" sequences are removed from the ".../...//" string in a sequential fashion, two instances of "../" would be removed from the original string, but the remaining characters would still form the "../" string.
  **Effectiveness:** High

- **Phase:** Implementation
  Inputs should be decoded and canonicalized to the application's current internal representation before being validated (CWE-180). Make sure that the application does not decode the same input twice (CWE-174). Such errors could be used to bypass allowlist validation schemes by introducing dangerous inputs after they have been checked.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-36|Absolute Path Traversal]]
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

- **Reference:** CVE-2001-0038
  Remote attackers can read arbitrary files by specifying the drive letter in the requested URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0038

- **Reference:** CVE-2001-0255
  FTP server allows remote attackers to list arbitrary directories by using the "ls" command and including the drive letter name (e.g. C:) in the requested pathname.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0255

- **Reference:** CVE-2001-0687
  FTP server allows a remote attacker to retrieve privileged system information by specifying arbitrary paths.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0687

- **Reference:** CVE-2001-0933
  FTP server allows remote attackers to list the contents of arbitrary drives via a ls command that includes the drive letter as an argument.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0933

- **Reference:** CVE-2002-0466
  Server allows remote attackers to browse arbitrary directories via a full pathname in the arguments to certain dynamic pages.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0466

- **Reference:** CVE-2002-1483
  Remote attackers can read arbitrary files via an HTTP request whose argument is a filename of the form "C:" (Drive letter), "//absolute/path", or ".." .
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1483

- **Reference:** CVE-2004-2488
  FTP server read/access arbitrary files using "C:\" filenames
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-2488

## Weakness Ordinalities

- Primary
- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-743|CERT C Secure Coding Standard (2008) Chapter 10 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-877|CERT C++ Secure Coding Section 09 - Input Output (FIO)]]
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

- 2008-07-01 — Eric Dalci — Cigital: updated Potential_Mitigations, Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2008-11-24 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2009-07-27 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2010-06-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-03-29 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Observed_Examples, Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Taxonomy_Mappings
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2021-03-15 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Functional_Areas
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Detection_Factors, Weakness_Ordinalities
