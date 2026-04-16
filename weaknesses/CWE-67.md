---
_id: "CWE-67"
title: "Improper Handling of Windows Device Names"
related:
  - "[[CWE-66|Improper Handling of File Names that Identify Virtual Resources]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
likelihood_of_exploit: "High"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Windows MS-DOS device names"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "FIO32-C"
    entry_name: "Do not perform operations on devices that are only appropriate for files"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "The CERT Oracle Secure Coding Standard for Java (2011)"
    entry_id: "FIO00-J"
    entry_name: "Do not operate on files in shared directories"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP16"
    entry_name: "Path Traversal"
references:
  - "[[REF-7|Writing Secure Code]]"
  - "[[REF-62|The Art of Software Security Assessment]]"
---

## Description

The product constructs pathnames from user input, but it does not handle or incorrectly handles a pathname containing a Windows device name such as AUX or CON. This typically leads to denial of service or an information exposure when the application attempts to process the pathname as a regular file.

## Extended Description

Not properly handling virtual filenames (e.g. AUX, CON, PRN, COM1, LPT1) can result in different types of vulnerabilities. In some cases an attacker can request a device via injection of a virtual filename in a URL, which may cause an error that leads to a denial of service or an error page that reveals sensitive information. A product that allows device names to bypass filtering runs the risk of an attacker injecting malicious code in a file with the name of a device.

## Background Details

Historically, there was a bug in the Windows operating system that caused a blue screen of death. Even after that issue was fixed DOS device names continue to be a factor.

## Common Consequences

- **Impact:** DoS: Crash, Exit, or Restart, Read Application Data, Other
  **Scope:** Availability, Confidentiality, Other

## Potential Mitigations

- **Phase:** Implementation
  Be familiar with the device names in the operating system where your system is deployed. Check input for these device names.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-66|Improper Handling of File Names that Identify Virtual Resources]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

- **Phase:** Operation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Operating Systems

- Class: Windows Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-2002-0106
  Server allows remote attackers to cause a denial of service via a series of requests to .JSP files that contain an MS-DOS device name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0106

- **Reference:** CVE-2002-0200
  Server allows remote attackers to cause a denial of service via an HTTP request for an MS-DOS device name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0200

- **Reference:** CVE-2002-1052
  Product allows remote attackers to use MS-DOS device names in HTTP requests to cause a denial of service or obtain the physical path of the server.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1052

- **Reference:** CVE-2001-0493
  Server allows remote attackers to cause a denial of service via a URL that contains an MS-DOS device name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0493

- **Reference:** CVE-2001-0558
  Server allows a remote attacker to create a denial of service via a URL request which includes a MS-DOS device name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0558

- **Reference:** CVE-2000-0168
  Microsoft Windows 9x operating systems allow an attacker to cause a denial of service via a pathname that includes file device names, aka the "DOS Device in Path Name" vulnerability.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0168

- **Reference:** CVE-2001-0492
  Server allows remote attackers to determine the physical path of the server via a URL containing MS-DOS device names.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0492

- **Reference:** CVE-2004-0552
  Product does not properly handle files whose names contain reserved MS-DOS device names, which can allow malicious code to bypass detection when it is installed, copied, or executed.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0552

- **Reference:** CVE-2005-2195
  Server allows remote attackers to cause a denial of service (application crash) via a URL with a filename containing a .cgi extension and an MS-DOS device name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-2195

## Weakness Ordinalities

- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1147|SEI CERT Oracle Secure Coding Standard for Java - Guidelines 13. Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1163|SEI CERT C Coding Standard - Guidelines 09. Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-743|CERT C Secure Coding Standard (2008) Chapter 10 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-857|The CERT Oracle Secure Coding Standard for Java (2011) Chapter 14 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-877|CERT C++ Secure Coding Section 09 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-981|SFP Secondary Cluster: Path Traversal]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-7|Writing Secure Code]] — by Michael Howard, David LeBlanc — https://www.microsoftpressstore.com/store/writing-secure-code-9780735617223
- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Relationships, Other_Notes, Taxonomy_Mappings, Weakness_Ordinalities
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2008-11-24 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2009-03-10 — CWE Content Team — MITRE: updated Description, Name
- 2009-10-29 — CWE Content Team — MITRE: updated Background_Details, Other_Notes
- 2010-09-27 — CWE Content Team — MITRE: updated Description
- 2011-03-29 — CWE Content Team — MITRE: updated Description
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences, Relationships, Taxonomy_Mappings
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Observed_Examples, References, Relationships, Taxonomy_Mappings
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-11-08 — CWE Content Team — MITRE: updated Affected_Resources, Applicable_Platforms, Causal_Nature, Likelihood_of_Exploit, References, Relationships, Taxonomy_Mappings
- 2018-03-27 — CWE Content Team — MITRE: updated References
- 2019-01-03 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Functional_Areas
