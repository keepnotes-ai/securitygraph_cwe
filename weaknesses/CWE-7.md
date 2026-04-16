---
_id: "CWE-7"
title: "J2EE Misconfiguration: Missing Custom Error Page"
related:
  - "[[CWE-756|Missing Custom Error Page]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
taxonomy_mappings:
  taxonomy_name: "7 Pernicious Kingdoms"
  entry_name: "J2EE Misconfiguration: Missing Error Handling"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
  - "[[REF-65|19 Deadly Sins of Software Security]]"
---

## Description

The default error page of a web application should not display sensitive information about the product.

## Extended Description

A Web application must define a default error page for 4xx errors (e.g. 404), 5xx (e.g. 500) errors and catch java.lang.Throwable exceptions to prevent attackers from mining information from the application container's built-in error response.

When an attacker explores a web site looking for vulnerabilities, the amount of information that the site provides is crucial to the eventual success or failure of any attempted attacks.

## Common Consequences

- **Impact:** Read Application Data
  **Scope:** Confidentiality
  A stack trace might show the attacker a malformed SQL query string, the type of database being used, and the version of the application container. This information enables the attacker to target known vulnerabilities in these components.

## Potential Mitigations

- **Phase:** Implementation
  Handle exceptions appropriately in source code.

- **Phase:** Implementation, System Configuration
  Always define appropriate error pages. The application configuration should specify a default error page in order to guarantee that the application will never leak error messages to an attacker. Handling standard HTTP error codes is useful and user-friendly in addition to being a good security practice, and a good configuration will also define a last-chance error handler that catches any exception that could possibly be thrown by the application.

- **Phase:** Implementation
  Do not attempt to process an error or attempt to mask it.

- **Phase:** Implementation
  Verify return values are correct and do not supply sensitive information about the system.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-756|Missing Custom Error Page]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Name: Java Undetermined prevalence

### Technologies

- Class: Web Based Undetermined prevalence
- Name: Web Server Undetermined prevalence

## Demonstrative Examples

### Example 1

In the snippet below, an unchecked runtime exception thrown from within the try block may cause the container to display its default error page (which may contain a full stack trace, among other things).

**Example Code (Bad, Java):**

```text
Public void doPost(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {try {...

} catch (ApplicationSpecificException ase) {logger.error("Caught: " + ase.toString());

}

}
```

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1405|Comprehensive Categorization: Improper Check or Handling of Exceptional Conditions]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-2|7PK - Environment]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-728|OWASP Top Ten 2004 Category A7 - Improper Error Handling]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-731|OWASP Top Ten 2004 Category A10 - Insecure Configuration Management]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-963|SFP Secondary Cluster: Exposed Data]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## References

- [[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]] — by Katrina Tsipenyuk, Brian Chess, Gary McGraw — https://samate.nist.gov/SSATTM_Content/papers/Seven%20Pernicious%20Kingdoms%20-%20Taxonomy%20of%20Sw%20Security%20Errors%20-%20Tsipenyuk%20-%20Chess%20-%20McGraw.pdf
- [[REF-65|19 Deadly Sins of Software Security]] — by M. Howard, D. LeBlanc, J. Viega

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Sean Eidemiller — Cigital: added/updated demonstrative examples
- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2009-03-10 — CWE Content Team — MITRE: updated Name, Relationships
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Demonstrative_Examples, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-06-23 — CWE Content Team — MITRE: updated Common_Consequences, Description, Other_Notes, Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated References
- 2020-02-24 — CWE Content Team — MITRE: updated References, Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Weakness_Ordinalities
