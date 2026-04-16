---
_id: "CWE-96"
title: "Improper Neutralization of Directives in Statically Saved Code ('Static Code Injection')"
related:
  - "[[CWE-94|Improper Control of Generation of Code ('Code Injection')]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
affected_resources: "File or Directory"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Direct Static Code Injection"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted Input to Command"
related_attack_patterns:
  -
    capec_id: "35"
  -
    capec_id: "73"
  -
    capec_id: "77"
  -
    capec_id: "81"
  -
    capec_id: "85"
---

## Description

The product receives input from an upstream component, but it does not neutralize or incorrectly neutralizes code syntax before inserting the input into an executable resource, such as a library, configuration file, or template.

## Common Consequences

- **Impact:** Read Files or Directories, Read Application Data
  **Scope:** Confidentiality
  The injected code could access restricted data / files.

- **Impact:** Bypass Protection Mechanism
  **Scope:** Access Control
  In some cases, injectable code controls authentication; this may lead to a remote vulnerability.

- **Impact:** Gain Privileges or Assume Identity
  **Scope:** Access Control
  Injected code can access resources that the attacker is directly prevented from accessing.

- **Impact:** Execute Unauthorized Code or Commands
  **Scope:** Integrity, Confidentiality, Availability, Other
  Code injection attacks can lead to loss of data integrity in nearly all cases as the control-plane data injected is always incidental to data recall or writing. Additionally, code injection can often result in the execution of arbitrary code.

- **Impact:** Hide Activities
  **Scope:** Non-Repudiation
  Often the actions performed by injected control code are unlogged.

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)

## Potential Mitigations

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, denylists can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.

- **Phase:** Implementation
  Perform proper output validation and escaping to neutralize all code syntax from data written to code files.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-94|Improper Control of Generation of Code ('Code Injection')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

- **Phase:** Implementation
  This issue is frequently found in PHP applications that allow users to set configuration variables that are stored within executable PHP files. Technically, this could also be performed in some compiled code (e.g., by byte-patching an executable), although it is highly unlikely.

## Applicable Platforms

### Languages

- Name: PHP Undetermined prevalence
- Name: Perl Undetermined prevalence
- Class: Interpreted Undetermined prevalence

## Demonstrative Examples

### Example 1

This example attempts to write user messages to a message file and allow users to view them.

**Example Code (Bad, PHP):**

```text
$MessageFile = "messages.out";
if ($_GET["action"] == "NewMessage") {$name = $_GET["name"];
$message = $_GET["message"];
$handle = fopen($MessageFile, "a+");
fwrite($handle, "<b>$name</b> says '$message'<hr>\n");
fclose($handle);
echo "Message Saved!<p>\n";

}
else if ($_GET["action"] == "ViewMessages") {include($MessageFile);

}
```

**Example Code (Attack):**

```text
name=h4x0r
message=%3C?php%20system(%22/bin/ls%20-l%22);?%3E
```

**Example Code (Attack):**

```text
<?php system("/bin/ls -l");?>
```

While the programmer intends for the MessageFile to only include data, an attacker can provide a message such as:

which will decode to the following:

The programmer thought they were just including the contents of a regular data file, but PHP parsed it and executed the code. Now, this code is executed any time people view messages.

Notice that XSS (CWE-79) is also possible in this situation.

## Observed Examples

- **Reference:** CVE-2002-0495
  Perl code directly injected into CGI library file from parameters to another CGI program.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0495

- **Reference:** CVE-2005-1876
  Direct PHP code injection into supporting template file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1876

- **Reference:** CVE-2005-1894
  Direct code injection into PHP script that can be accessed by attacker.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1894

- **Reference:** CVE-2003-0395
  PHP code from User-Agent HTTP header directly inserted into log file implemented as PHP script.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-0395

- **Reference:** CVE-2007-6652
  chain: execution after redirect allows non-administrator to perform static code injection.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2007-6652

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-35
- CAPEC-73
- CAPEC-77
- CAPEC-81
- CAPEC-85

## Notes

- **Relationship:** "HTML injection" (see CWE-79: XSS) could be thought of as an example of this, but the code is injected and executed on the client side, not the server side. Server-Side Includes (SSI) are an example of direct static code injection.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Potential_Mitigations, Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Relationships, Other_Notes, Taxonomy_Mappings, Weakness_Ordinalities
- 2009-05-27 — CWE Content Team — MITRE: updated Description, Name
- 2010-04-05 — CWE Content Team — MITRE: updated Description, Name
- 2010-06-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Demonstrative_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-02-21 — CWE Content Team — MITRE: updated Observed_Examples
- 2014-06-23 — CWE Content Team — MITRE: updated Enabling_Factors_for_Exploitation, Other_Notes, Relationship_Notes
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-05-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2017-11-08 — CWE Content Team — MITRE: updated Affected_Resources, Applicable_Platforms, Causal_Nature, Demonstrative_Examples, Enabling_Factors_for_Exploitation, Modes_of_Introduction, Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships, Taxonomy_Mappings
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2021-03-15 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2022-10-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Modes_of_Introduction, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Detection_Factors, Relationships
