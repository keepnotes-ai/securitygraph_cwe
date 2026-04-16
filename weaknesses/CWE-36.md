---
_id: "CWE-36"
title: "Absolute Path Traversal"
related:
  - "[[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]"
  - "[[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]"
  - "[[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Absolute Path Traversal"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP16"
    entry_name: "Path Traversal"
related_attack_patterns:
  capec_id: "597"
references:
  - "[[REF-62|The Art of Software Security Assessment]]"
  - "[[REF-1448|Secure by Design Alert: Eliminating Directory Traversal Vulnerabilities in Software]]"
  - "[[REF-1481|D3FEND: Application Layer Firewall]]"
---

## Description

The product uses external input to construct a pathname that should be within a restricted directory, but it does not properly neutralize absolute path sequences such as "/abs/path" that can resolve to a location that is outside of that directory.

## Extended Description

This allows attackers to traverse the file system to access files or directories that are outside of the restricted directory.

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
  The attacker may be able to overwrite, delete, or corrupt unexpected critical files such as programs, libraries, or important data. This may prevent the product from working at all and in the case of a protection mechanisms such as authentication, it has the potential to lockout every user of the product.

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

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

- **Phase:** Operation
  Use an application firewall that can detect attacks against this weakness. It can be beneficial in cases in which the code cannot be fixed (because it is controlled by a third party), as an emergency prevention measure while more comprehensive software assurance measures are applied, or to provide defense in depth [REF-1481].
  **Effectiveness:** Moderate
  **Effectiveness Notes:** An application firewall might not cover all possible input vectors. In addition, attack techniques might be available to bypass the protection mechanism, such as using malformed inputs that can still be processed by the component that receives those inputs. Depending on functionality, an application firewall might inadvertently reject or modify legitimate requests. Finally, some manual effort may be required for customization.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]
  **View:** [[CWE-1305|CISQ Quality Measures (2020)]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]
  **View:** [[CWE-1340|CISQ Data Protection Measures]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Technologies

- Class: Not Technology-Specific Undetermined prevalence
- Class: Web Based Undetermined prevalence
- Name: AI/ML Undetermined prevalence

## Functional Areas

- File Processing

## Demonstrative Examples

### Example 1

In the example below, the path to a dictionary file is read from a system property and used to initialize a File object.

**Example Code (Bad, Java):**

```text
String filename = System.getProperty("com.domain.application.dictionaryFile");
File dictionaryFile = new File(filename);
```

However, the path is not validated or modified to prevent it from containing relative or absolute path sequences before creating the File object. This allows anyone who can control the system property to determine what file is used. Ideally, the path should be resolved relative to some kind of application or user home directory.

### Example 2

This script intends to read a user-supplied file from the current directory. The user inputs the relative path to the file and the script uses Python's os.path.join() function to combine the path to the current working directory with the provided path to the specified file. This results in an absolute path to the desired file. If the file does not exist when the script attempts to read it, an error is printed to the user.

**Example Code (Bad, Python):**

```text
import os

                  import sys

                  def main():
filename = sys.argv[1]

                     path = os.path.join(os.getcwd(), filename)

                     try:
with open(path, 'r') as f:
file_data = f.read()

                     except FileNotFoundError as e:
print("Error - file not found")

                  main()
```

**Example Code (Good, Python):**

```text
import os

                     import sys

                     def main():
filename = sys.argv[1]

                       path = os.path.normpath(f"{os.getcwd()}{os.sep}{filename}")

		       if path.startswith("/home/cwe/documents/"):
try:
with open(path, 'r') as f:
file_data = f.read()

			 except FileNotFoundError as e:
print("Error - file not found")

                     main()
```

However, if the user supplies an absolute path, the os.path.join() function will discard the path to the current working directory and use only the absolute path provided. For example, if the current working directory is /home/user/documents, but the user inputs /etc/passwd, os.path.join() will use only /etc/passwd, as it is considered an absolute path. In the above scenario, this would cause the script to access and read the /etc/passwd file.

The constructed path string uses os.sep to add the appropriate separation character for the given operating system (e.g. '\' or '/') and the call to os.path.normpath() removes any additional slashes that may have been entered - this may occur particularly when using a Windows path. The path is checked against an expected directory (/home/cwe/documents); otherwise, an attacker could provide relative path sequences like ".." to cause normpath() to generate paths that are outside the intended directory (CWE-23). By putting the pieces of the path string together in this fashion, the script avoids a call to os.path.join() and any potential issues that might arise if an absolute path is entered. With this version of the script, if the current working directory is /home/cwe/documents, and the user inputs /etc/passwd, the resulting path will be /home/cwe/documents/etc/passwd. The user is therefore contained within the current working directory as intended.

## Observed Examples

- **Reference:** CVE-2024-0520
  Product for managing datasets for AI model training and evaluation allows both relative (CWE-23) and absolute (CWE-36) path traversal to overwrite files via the Content-Disposition header
  **Link:** https://www.cve.org/CVERecord?id=CVE-2024-0520

- **Reference:** CVE-2022-31503
  Python package constructs filenames using an unsafe os.path.join call on untrusted input, allowing absolute path traversal because os.path.join resets the pathname to an absolute path that is specified as part of the input.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2022-31503

- **Reference:** CVE-2002-1345
  Multiple FTP clients write arbitrary files via absolute paths in server responses
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1345

- **Reference:** CVE-2001-1269
  ZIP file extractor allows full path
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1269

- **Reference:** CVE-2002-1818
  Path traversal using absolute pathname
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1818

- **Reference:** CVE-2002-1913
  Path traversal using absolute pathname
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1913

- **Reference:** CVE-2005-2147
  Path traversal using absolute pathname
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-2147

- **Reference:** CVE-2000-0614
  Arbitrary files may be overwritten via compressed attachments that specify absolute path names for the decompressed output.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2000-0614

- **Reference:** CVE-1999-1263
  Mail client allows remote attackers to overwrite arbitrary files via an e-mail message containing a uuencoded attachment that specifies the full pathname for the file to be modified.
  **Link:** https://www.cve.org/CVERecord?id=CVE-1999-1263

- **Reference:** CVE-2003-0753
  Remote attackers can read arbitrary files via a full pathname to the target file in config parameter.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-0753

- **Reference:** CVE-2002-1525
  Remote attackers can read arbitrary files via an absolute pathname.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1525

- **Reference:** CVE-2001-0038
  Remote attackers can read arbitrary files by specifying the drive letter in the requested URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0038

- **Reference:** CVE-2001-0255
  FTP server allows remote attackers to list arbitrary directories by using the "ls" command and including the drive letter name (e.g. C:) in the requested pathname.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0255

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

- **Reference:** CVE-2001-0687
  FTP server allows a remote attacker to retrieve privileged web server system information by specifying arbitrary paths in the UNC format (\\computername\sharename).
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0687

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1404|Comprehensive Categorization: File Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1436|OWASP Top Ten 2025 Category A01:2025 - Broken Access Control]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-981|SFP Secondary Cluster: Path Traversal]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-597

## References

- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh
- [[REF-1448|Secure by Design Alert: Eliminating Directory Traversal Vulnerabilities in Software]] — by Cybersecurity and Infrastructure Security Agency — https://www.cisa.gov/resources-tools/resources/secure-design-alert-eliminating-directory-traversal-vulnerabilities-software — (URL validated: 2024-07-14)
- [[REF-1481|D3FEND: Application Layer Firewall]] — by D3FEND — https://d3fend.mitre.org/dao/artifact/d3f:ApplicationLayerFirewall/ — (URL validated: 2025-09-06)

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Sean Eidemiller — Cigital: added/updated demonstrative examples
- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2010-02-16 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2010-06-21 — CWE Content Team — MITRE: updated Demonstrative_Examples, Description
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences, Relationships, Taxonomy_Mappings
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Demonstrative_Examples, Observed_Examples, References, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-01-19 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2020-08-20 — CWE Content Team — MITRE: updated Relationships
- 2020-12-10 — CWE Content Team — MITRE: updated Relationships
- 2021-03-15 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2022-10-13 — CWE Content Team — MITRE: updated Observed_Examples
- 2023-01-31 — CWE Content Team — MITRE: updated Common_Consequences, Description
- 2023-04-27 — CWE Content Team — MITRE: updated Demonstrative_Examples, Detection_Factors, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2024-07-16 — CWE Content Team — MITRE (4.15, 2024-07-16): updated References
- 2024-11-19 — CWE Content Team — MITRE (4.16, 2024-11-19): updated Demonstrative_Examples
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Affected_Resources, Applicable_Platforms, Functional_Areas, Observed_Examples, Potential_Mitigations, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Relationships, Weakness_Ordinalities
