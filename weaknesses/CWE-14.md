---
_id: "CWE-14"
title: "Compiler Removal of Code to Clear Buffers"
related:
  - "[[CWE-733|Compiler Optimization Removal or Modification of Security-critical Code]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
affected_resources: "Memory"
taxonomy_mappings:
  -
    taxonomy_name: "7 Pernicious Kingdoms"
    entry_name: "Insecure Compiler Optimization"
  -
    taxonomy_name: "PLOVER"
    entry_name: "Sensitive memory uncleared by compiler optimization"
  -
    taxonomy_name: "OWASP Top Ten 2004"
    entry_id: "A8"
    entry_name: "Insecure Storage"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "MSC06-C"
    entry_name: "Be aware of compiler optimization when dealing with sensitive data"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP23"
    entry_name: "Exposed Data"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
  - "[[REF-7|Writing Secure Code]]"
  - "[[REF-124|When scrubbing secrets in memory doesn't work]]"
  - "[[REF-125|Some Bad News and Some Good News]]"
  - "[[REF-126|GNU GCC: Optimizer Removes Code Necessary for Security]]"
---

## Description

Sensitive memory is cleared according to the source code, but compiler optimizations leave the memory untouched when it is not read from again, aka "dead store removal."

## Extended Description

This compiler optimization error occurs when:

1. Secret data are stored in memory.
2. The secret data are scrubbed from memory by overwriting its contents.
3. The source code is compiled using an optimizing compiler, which identifies and removes the function that overwrites the contents as a dead store because the memory is not used subsequently.

## Common Consequences

- **Impact:** Read Memory, Bypass Protection Mechanism
  **Scope:** Confidentiality, Access Control
  This weakness will allow data that has not been cleared from memory to be read. If this data contains sensitive password information, then an attacker can read the password and use the information to bypass protection mechanisms.

## Detection Methods

- **Method:** Black Box
  This specific weakness is impossible to detect using black box methods. While an analyst could examine memory to see that it has not been scrubbed, an analysis of the executable would not be successful. This is because the compiler has already removed the relevant code. Only the source code shows whether the programmer intended to clear the memory or not, so this weakness is indistinguishable from others.
  **Effectiveness:** Limited

- **Method:** White Box
  This weakness is only detectable using white box methods (see black box detection factor). Careful analysis is required to determine if the code is likely to be removed by the compiler.

## Potential Mitigations

- **Phase:** Implementation
  Store the sensitive data in a "volatile" memory location if available.

- **Phase:** Build and Compilation
  If possible, configure your compiler so that it does not remove dead stores.

- **Phase:** Architecture and Design
  Where possible, encrypt sensitive data that are used by a software system.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-733|Compiler Optimization Removal or Modification of Security-critical Code]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

- **Phase:** Build and Compilation

## Applicable Platforms

### Languages

- Name: C Undetermined prevalence
- Name: C++ Undetermined prevalence
- Class: Compiled Undetermined prevalence

## Demonstrative Examples

### Example 1

The following code reads a password from the
              user, uses the password to connect to a back-end
              mainframe, and then attempts to scrub the password from
              memory using memset().

**Example Code (Bad, C):**

```text
void GetData(char *MFAddr) {
				 char pwd[64];

				   if (GetPasswordFromUser(pwd, sizeof(pwd))) {
				   if (ConnectToMainframe(MFAddr, pwd)) {
					 *// Interaction with mainframe*

					 }

				   }

				   memset(pwd, 0, sizeof(pwd));

				 }
```

The code in the example will behave
               correctly if it is executed verbatim, but if the code
               is compiled using an optimizing compiler, then the call to
               memset() might be removed as a dead store, because the
               buffer pwd is not used after its value is overwritten.
               Because the buffer pwd contains a sensitive
               value, the application may be vulnerable to attack if
               the data are left memory resident. If attackers are
               able to access the correct region of memory, they may
               use the recovered password to gain control of the
               system.

It is common practice to overwrite sensitive
               data manipulated in memory, such as passwords or
               cryptographic keys, in order to prevent attackers from
               learning system secrets. However, with the advent of
               optimizing compilers, programs do not always behave as
               their source code alone would suggest. In the example,
               the compiler interprets the call to memset() as dead
               code because the memory being written to is not
               subsequently used, despite the fact that there is
               clearly a security motivation for the operation to
               occur. The problem here is that many compilers, and in
               fact many programming languages, do not take this and
               other security concerns into consideration in their
               efforts to improve efficiency.

Attackers typically exploit this type of
               vulnerability by using a core dump or runtime mechanism
               to access the memory used by a particular application
               and recover the secret information. Once an attacker
               has access to the secret information, it is relatively
               straightforward to further exploit the system and
               possibly compromise other resources with which the
               application interacts.

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1398|Comprehensive Categorization: Component Interaction]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-2|7PK - Environment]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-729|OWASP Top Ten 2004 Category A8 - Insecure Storage]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-747|CERT C Secure Coding Standard (2008) Chapter 14 - Miscellaneous (MSC)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-883|CERT C++ Secure Coding Section 49 - Miscellaneous (MSC)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-963|SFP Secondary Cluster: Exposed Data]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]] — by Katrina Tsipenyuk, Brian Chess, Gary McGraw — https://samate.nist.gov/SSATTM_Content/papers/Seven%20Pernicious%20Kingdoms%20-%20Taxonomy%20of%20Sw%20Security%20Errors%20-%20Tsipenyuk%20-%20Chess%20-%20McGraw.pdf
- [[REF-7|Writing Secure Code]] — by Michael Howard, David LeBlanc — https://www.microsoftpressstore.com/store/writing-secure-code-9780735617223
- [[REF-124|When scrubbing secrets in memory doesn't work]] — by Michael Howard — https://seclists.org/bugtraq/2002/Nov/48 — (URL validated: 2025-07-24)
- [[REF-125|Some Bad News and Some Good News]] — by Michael Howard — https://learn.microsoft.com/en-us/previous-versions/ms972826(v=msdn.10) — (URL validated: 2023-04-07)
- [[REF-126|GNU GCC: Optimizer Removes Code Necessary for Security]] — by Joseph Wagner — https://seclists.org/bugtraq/2002/Nov/266 — (URL validated: 2023-04-07)

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Relationships
- 2008-11-24 — CWE Content Team — MITRE: updated Applicable_Platforms, Description, Detection_Factors, Other_Notes, Potential_Mitigations, Relationships, Taxonomy_Mappings, Time_of_Introduction
- 2009-05-27 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2010-02-16 — CWE Content Team — MITRE: updated References
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, References, Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-01-19 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated References, Relationships, Taxonomy_Mappings
- 2018-03-27 — CWE Content Team — MITRE: updated References, Type
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated References, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2024-02-29 — CWE Content Team — MITRE (4.14, 2024-02-29): updated Demonstrative_Examples, Description
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Demonstrative_Examples, Detection_Factors, Weakness_Ordinalities
