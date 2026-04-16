---
_id: "CWE-66"
title: "Improper Handling of File Names that Identify Virtual Resources"
related:
  - "[[CWE-706|Use of Incorrectly-Resolved Name or Reference]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
affected_resources: "File or Directory"
taxonomy_mappings:
  taxonomy_name: "PLOVER"
  entry_name: "Virtual Files"
references:
  - "[[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]]"
---

## Description

The product does not handle or incorrectly handles a file name that identifies a "virtual" resource that is not directly specified within the directory that is associated with the file name, causing the product to perform file-based operations on a resource that is not a file.

## Extended Description

Virtual file names are represented like normal file names, but they are effectively aliases for other resources that do not behave like normal files. Depending on their functionality, they could be alternate entities. They are not necessarily listed in directories.

## Common Consequences

- **Impact:** Other
  **Scope:** Other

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

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-706|Use of Incorrectly-Resolved Name or Reference]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

- **Phase:** Operation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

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

- **Reference:** CVE-1999-0278
  In IIS, remote attackers can obtain source code for ASP files by appending "::$DATA" to the URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-0278

- **Reference:** CVE-2004-1084
  Server allows remote attackers to read files and resource fork content via HTTP requests to certain special file names related to multiple data streams in HFS+.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1084

- **Reference:** CVE-2002-0106
  Server allows remote attackers to cause a denial of service via a series of requests to .JSP files that contain an MS-DOS device name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0106

## Weakness Ordinalities

- Primary
- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1219|File Handling Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-981|SFP Secondary Cluster: Path Traversal]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]] — by Gregory Larsen, E. Kenneth Hong Fong, David A. Wheeler, Rama S. Moorthy — https://www.ida.org/-/media/feature/publications/s/st/stateoftheart-resources-soar-for-software-vulnerability-detection-test-and-evaluation/p-5061.ashx — (URL validated: 2025-09-05)

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Description, Relationships, Taxonomy_Mappings, Type
- 2009-03-10 — CWE Content Team — MITRE: updated Description, Name
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Detection_Factors, Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Affected_Resources, Applicable_Platforms, Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2023-10-26 — CWE Content Team — MITRE: updated Observed_Examples
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Detection_Factors, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Demonstrative_Examples, Weakness_Ordinalities
