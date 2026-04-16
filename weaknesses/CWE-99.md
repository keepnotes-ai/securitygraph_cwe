---
_id: "CWE-99"
title: "Improper Control of Resource Identifiers ('Resource Injection')"
related:
  - "[[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]"
  - "[[CWE-706|Use of Incorrectly-Resolved Name or Reference]]"
  - "[[CWE-73|External Control of File Name or Path]]"
abstraction: "Class"
structure: "Simple"
status: "Draft"
likelihood_of_exploit: "High"
taxonomy_mappings:
  -
    taxonomy_name: "7 Pernicious Kingdoms"
    entry_name: "Resource Injection"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted input to command"
  -
    taxonomy_name: "OMG ASCSM"
    entry_id: "ASCSM-CWE-99"
related_attack_patterns:
  -
    capec_id: "10"
  -
    capec_id: "240"
  -
    capec_id: "75"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
  - "[[REF-962|Automated Source Code Security Measure (ASCSM)]]"
---

## Description

The product receives input from an upstream component, but it does not restrict or incorrectly restricts the input before it is used as an identifier for a resource that may be outside the intended sphere of control.

## Extended Description

A resource injection issue occurs when the following two conditions are met:

1. An attacker can specify the identifier used to access a system resource. For example, an attacker might be able to specify part of the name of a file to be opened or a port number to be used.
2. By specifying the resource, the attacker gains a capability that would not otherwise be permitted. For example, the program may give the attacker the ability to overwrite the specified file, run with a configuration controlled by the attacker, or transmit sensitive information to a third-party server.

This may enable an attacker to access or modify otherwise protected system resources.

## Alternate Terms

- **Term:** Insecure Direct Object Reference
  OWASP uses this term, although it is effectively the same as resource injection.

## Common Consequences

- **Impact:** Read Application Data, Modify Application Data, Read Files or Directories, Modify Files or Directories
  **Scope:** Confidentiality, Integrity
  An attacker could gain access to or modify sensitive data or system resources. This could allow access to protected files or directories including configuration files and files containing sensitive information.

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, it can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** PeerOf
  **Target:** [[CWE-706|Use of Incorrectly-Resolved Name or Reference]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** CanAlsoBe
  **Target:** [[CWE-73|External Control of File Name or Path]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Architecture and Design

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

## Demonstrative Examples

### Example 1

The following Java code uses input from an HTTP request to create a file name. The programmer has not considered the possibility that an attacker could provide a file name such as "../../tomcat/conf/server.xml", which causes the application to delete one of its own configuration files.

**Example Code (Bad, Java):**

```text
String rName = request.getParameter("reportName");
File rFile = new File("/usr/local/apfr/reports/" + rName);
...
rFile.delete();
```

### Example 2

The following code uses input from the command line to determine which file to open and echo back to the user. If the program runs with privileges and malicious users can create soft links to the file, they can use the program to read the first part of any file on the system.

**Example Code (Bad, C++):**

```text
ifstream ifs(argv[0]);
string s;
ifs >> s;
cout << s;
```

The kind of resource the data affects indicates the kind of content that may be dangerous. For example, data containing special characters like period, slash, and backslash, are risky when used in methods that interact with the file system. (Resource injection, when it is related to file system resources, sometimes goes by the name "path manipulation.") Similarly, data that contains URLs and URIs is risky for functions that create remote connections.

## Observed Examples

- **Reference:** CVE-2013-4787
  chain: mobile OS verifies cryptographic signature of file in an archive, but then installs a different file with the same name that is also listed in the archive.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2013-4787

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1005|7PK - Input Validation and Representation]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1131|CISQ Quality Measures (2016) - Security]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1308|CISQ Quality Measures - Security]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-813|OWASP Top Ten 2010 Category A4 - Insecure Direct Object References]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-932|OWASP Top Ten 2013 Category A4 - Insecure Direct Object References]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1340|CISQ Data Protection Measures]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed-with-Review

**Reason:** Abstraction

**Rationale:** This CWE entry is a Class and might have Base-level children that would be more appropriate

**Comments:** Examine children of this entry to see if there is a better fit

## Related Attack Patterns

- CAPEC-10
- CAPEC-240
- CAPEC-75

## References

- [[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]] — by Katrina Tsipenyuk, Brian Chess, Gary McGraw — https://samate.nist.gov/SSATTM_Content/papers/Seven%20Pernicious%20Kingdoms%20-%20Taxonomy%20of%20Sw%20Security%20Errors%20-%20Tsipenyuk%20-%20Chess%20-%20McGraw.pdf
- [[REF-962|Automated Source Code Security Measure (ASCSM)]] — by Object Management Group (OMG) — http://www.omg.org/spec/ASCSM/1.0/

## Notes

- **Relationship:** Resource injection that involves resources stored on the filesystem goes by the name path manipulation (CWE-73).

- **Maintenance:** The relationship between CWE-99 and CWE-610 needs further investigation and clarification. They might be duplicates. CWE-99 "Resource Injection," as originally defined in Seven Pernicious Kingdoms taxonomy, emphasizes the "identifier used to access a system resource" such as a file name or port number, yet it explicitly states that the "resource injection" term does not apply to "path manipulation," which effectively identifies the path at which a resource can be found and could be considered to be one aspect of a resource identifier. Also, CWE-610 effectively covers any type of resource, whether that resource is at the system layer, the application layer, or the code layer.

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-08-01 — KDM Analytics: added/updated white box definitions
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings, Weakness_Ordinalities
- 2009-05-27 — CWE Content Team — MITRE: updated Description, Name
- 2009-07-17 — KDM Analytics: Improved the White_Box_Definition
- 2009-07-27 — CWE Content Team — MITRE: updated White_Box_Definitions
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences, Other_Notes
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-02-21 — CWE Content Team — MITRE: updated Alternate_Terms, Maintenance_Notes, Other_Notes, Relationships
- 2013-07-17 — CWE Content Team — MITRE: updated Relationships
- 2014-06-23 — CWE Content Team — MITRE: updated Alternate_Terms, Description, Relationship_Notes, Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2015-12-07 — CWE Content Team — MITRE: updated Relationships
- 2017-01-19 — CWE Content Team — MITRE: updated Relationships
- 2017-05-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature, Modes_of_Introduction, Relationships, White_Box_Definitions
- 2019-01-03 — CWE Content Team — MITRE: updated References, Relationships, Taxonomy_Mappings
- 2019-06-20 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Other_Notes, Potential_Mitigations, References, Relationships, Type
- 2020-08-20 — CWE Content Team — MITRE: updated Relationships
- 2020-12-10 — CWE Content Team — MITRE: updated Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Detection_Factors, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2023-10-26 — CWE Content Team — MITRE: updated Observed_Examples
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Relationships
