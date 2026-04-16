---
_id: "CWE-41"
title: "Improper Resolution of Path Equivalence"
related:
  - "[[CWE-706|Use of Incorrectly-Resolved Name or Reference]]"
  - "[[CWE-863|Incorrect Authorization]]"
  - "[[CWE-1390|Weak Authentication]]"
abstraction: "Base"
structure: "Simple"
status: "Incomplete"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Path Equivalence"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "FIO02-C"
    entry_name: "Canonicalize path names originating from untrusted sources"
related_attack_patterns:
  capec_id: "3"
references:
  - "[[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]]"
---

## Description

The product is vulnerable to file system contents disclosure through path equivalence. Path equivalence involves the use of special characters in file and directory names. The associated manipulations are intended to generate multiple names for the same object.

## Extended Description

Path equivalence is usually employed in order to circumvent access controls expressed using an incomplete set of file name or file path representations. This is different from path traversal, wherein the manipulations are performed to generate a name for a different object.

## Common Consequences

- **Impact:** Read Files or Directories, Modify Files or Directories, Bypass Protection Mechanism
  **Scope:** Confidentiality, Integrity, Access Control
  An attacker may be able to traverse the file system to unintended locations and read or overwrite the contents of unexpected files. If the files are used for a security mechanism than an attacker may be able to bypass the mechanism.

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

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, denylists can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.

- **Phase:** Implementation
  Use and specify an output encoding that can be handled by the downstream component that is reading the output. Common encodings include ISO-8859-1, UTF-7, and UTF-8. When an encoding is not specified, a downstream component may choose a different encoding, either by assuming a default encoding or automatically inferring which encoding is being used, which can be erroneous. When the encodings are inconsistent, the downstream component might treat some character or byte sequences as special, even if they are not special in the original encoding. Attackers might then be able to exploit this discrepancy and conduct injection attacks; they even might be able to bypass protection mechanisms that assume the original encoding is also being used by the downstream component.

- **Phase:** Implementation
  Inputs should be decoded and canonicalized to the application's current internal representation before being validated (CWE-180). Make sure that the application does not decode the same input twice (CWE-174). Such errors could be used to bypass allowlist validation schemes by introducing dangerous inputs after they have been checked.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-706|Use of Incorrectly-Resolved Name or Reference]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-863|Incorrect Authorization]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** ChildOf
  **Target:** [[CWE-1390|Weak Authentication]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

## Functional Areas

- File Processing

## Observed Examples

- **Reference:** CVE-2000-1114
  Source code disclosure using trailing dot
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-1114

- **Reference:** CVE-2002-1986
  Source code disclosure using trailing dot
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1986

- **Reference:** CVE-2004-2213
  Source code disclosure using trailing dot or trailing encoding space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-2213

- **Reference:** CVE-2005-3293
  Source code disclosure using trailing dot
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-3293

- **Reference:** CVE-2004-0061
  Bypass directory access restrictions using trailing dot in URL
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0061

- **Reference:** CVE-2000-1133
  Bypass directory access restrictions using trailing dot in URL
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-1133

- **Reference:** CVE-2001-1386
  Bypass check for ".lnk" extension using ".lnk."
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1386

- **Reference:** CVE-2001-0693
  Source disclosure via trailing encoded space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0693

- **Reference:** CVE-2001-0778
  Source disclosure via trailing encoded space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0778

- **Reference:** CVE-2001-1248
  Source disclosure via trailing encoded space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1248

- **Reference:** CVE-2004-0280
  Source disclosure via trailing encoded space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0280

- **Reference:** CVE-2005-0622
  Source disclosure via trailing encoded space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0622

- **Reference:** CVE-2005-1656
  Source disclosure via trailing encoded space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1656

- **Reference:** CVE-2002-1603
  Source disclosure via trailing encoded space "%20"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1603

- **Reference:** CVE-2001-0054
  Multi-Factor Vulnerability (MFV). directory traversal and other issues in FTP server using Web encodings such as "%20"; certain manipulations have unusual side effects.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0054

- **Reference:** CVE-2002-1451
  Trailing space ("+" in query string) leads to source code disclosure.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1451

- **Reference:** CVE-2000-0293
  Filenames with spaces allow arbitrary file deletion when the product does not properly quote them; some overlap with path traversal.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0293

- **Reference:** CVE-2001-1567
  "+" characters in query string converted to spaces before sensitive file/extension (internal space), leading to bypass of access restrictions to the file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1567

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

- **Reference:** CVE-2002-1483
  Read files with full pathname using multiple internal slash.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1483

- **Reference:** CVE-1999-1456
  Server allows remote attackers to read arbitrary files via a GET request with more than one leading / (slash) character in the filename.
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-1456

- **Reference:** CVE-2004-0578
  Server allows remote attackers to read arbitrary files via leading slash (//) characters in a URL request.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0578

- **Reference:** CVE-2002-0275
  Server allows remote attackers to bypass authentication and read restricted files via an extra / (slash) in the requested URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0275

- **Reference:** CVE-2004-1032
  Product allows local users to delete arbitrary files or create arbitrary empty files via a target filename with a large number of leading slash (/) characters.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1032

- **Reference:** CVE-2002-1238
  Server allows remote attackers to bypass access restrictions for files via an HTTP request with a sequence of multiple / (slash) characters such as http://www.example.com///file/.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1238

- **Reference:** CVE-2004-1878
  Product allows remote attackers to bypass authentication, obtain sensitive information, or gain access via a direct request to admin/user.pl preceded by // (double leading slash).
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1878

- **Reference:** CVE-2005-1365
  Server allows remote attackers to execute arbitrary commands via a URL with multiple leading "/" (slash) characters and ".." sequences.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1365

- **Reference:** CVE-2000-1050
  Access directory using multiple leading slash.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-1050

- **Reference:** CVE-2001-1072
  Bypass access restrictions via multiple leading slash, which causes a regular expression to fail.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1072

- **Reference:** CVE-2004-0235
  Archive extracts to arbitrary files using multiple leading slash in filenames in the archive.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0235

- **Reference:** CVE-2002-1078
  Directory listings in web server using multiple trailing slash
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1078

- **Reference:** CVE-2004-0847
  web framework for .NET allows remote attackers to bypass authentication for .aspx files in restricted directories via a request containing a (1) "\" (backslash) or (2) "%5C" (encoded backslash)
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0847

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

- **Reference:** CVE-2004-0696
  List directories using desired path and "*"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0696

- **Reference:** CVE-2002-0433
  List files in web server using "*.ext"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0433

- **Reference:** CVE-2001-1152
  Proxy allows remote attackers to bypass denylist restrictions and connect to unauthorized web servers by modifying the requested URL, including (1) a // (double slash), (2) a /SUBDIR/.. where the desired file is in the parentdir, (3) a /./, or (4) URL-encoded characters.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1152

- **Reference:** CVE-2000-0191
  application check access for restricted URL before canonicalization
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0191

- **Reference:** CVE-2005-1366
  CGI source disclosure using "dirname/../cgi-bin"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1366

- **Reference:** CVE-1999-0012
  Multiple web servers allow restriction bypass using 8.3 names instead of long names
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-0012

- **Reference:** CVE-2001-0795
  Source code disclosure using 8.3 file name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0795

- **Reference:** CVE-2005-0471
  Multi-Factor Vulnerability. Product generates temporary filenames using long filenames, which become predictable in 8.3 format.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0471

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1219|File Handling Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-723|OWASP Top Ten 2004 Category A2 - Broken Access Control]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-743|CERT C Secure Coding Standard (2008) Chapter 10 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-877|CERT C++ Secure Coding Section 09 - Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-981|SFP Secondary Cluster: Path Traversal]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-3

## References

- [[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]] — by Gregory Larsen, E. Kenneth Hong Fong, David A. Wheeler, Rama S. Moorthy — https://www.ida.org/-/media/feature/publications/s/st/stateoftheart-resources-soar-for-software-vulnerability-detection-test-and-evaluation/p-5061.ashx — (URL validated: 2025-09-05)

## Notes

- **Relationship:** Some of these manipulations could be effective in path traversal issues, too.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Potential_Mitigations, Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings, Type
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2008-11-24 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2009-03-10 — CWE Content Team — MITRE: updated Relationships
- 2009-05-27 — CWE Content Team — MITRE: updated Name
- 2009-07-27 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-03-29 — CWE Content Team — MITRE: updated Other_Notes, Potential_Mitigations, Relationship_Notes
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Observed_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Detection_Factors, Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Affected_Resources, Applicable_Platforms, Relationships, Taxonomy_Mappings
- 2019-06-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Observed_Examples, Potential_Mitigations, Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2023-10-26 — CWE Content Team — MITRE: updated Observed_Examples
- 2024-02-29 — CWE Content Team — MITRE (4.14, 2024-02-29): updated Observed_Examples
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Detection_Factors, Functional_Areas, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Observed_Examples, Relationships, Weakness_Ordinalities
