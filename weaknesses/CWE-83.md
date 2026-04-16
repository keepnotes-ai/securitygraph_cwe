---
_id: "CWE-83"
title: "Improper Neutralization of Script in Attributes in a Web Page"
related:
  - "[[CWE-79|Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "XSS using Script in Attributes"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted input to command"
related_attack_patterns:
  -
    capec_id: "243"
  -
    capec_id: "244"
  -
    capec_id: "588"
---

## Description

The product does not neutralize or incorrectly neutralizes "javascript:" or other URIs from dangerous attributes within tags, such as onmouseover, onload, onerror, or style.

## Common Consequences

- **Impact:** Read Application Data, Execute Unauthorized Code or Commands
  **Scope:** Confidentiality, Integrity, Availability

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Implementation
  Carefully check each input parameter against a rigorous positive specification (allowlist) defining the specific characters and format allowed. All input should be neutralized, not just parameters that the user is supposed to specify, but all data in the request, including tag attributes, hidden fields, cookies, headers, the URL itself, and so forth. A common mistake that leads to continuing XSS vulnerabilities is to validate only fields that are expected to be redisplayed by the site. We often encounter data from the request that is reflected by the application server or the application that the development team did not anticipate. Also, a field that is not currently reflected may be used by a future developer. Therefore, validating ALL parts of the HTTP request is recommended.

- **Phase:** Implementation
  Use and specify an output encoding that can be handled by the downstream component that is reading the output. Common encodings include ISO-8859-1, UTF-7, and UTF-8. When an encoding is not specified, a downstream component may choose a different encoding, either by assuming a default encoding or automatically inferring which encoding is being used, which can be erroneous. When the encodings are inconsistent, the downstream component might treat some character or byte sequences as special, even if they are not special in the original encoding. Attackers might then be able to exploit this discrepancy and conduct injection attacks; they even might be able to bypass protection mechanisms that assume the original encoding is also being used by the downstream component.

  The problem of inconsistent output encodings often arises in web pages. If an encoding is not specified in an HTTP header, web browsers often guess about which encoding is being used. This can open up the browser to subtle XSS attacks.

- **Phase:** Implementation
  With Struts, write all data from form beans with the bean's filter attribute set to true.

- **Phase:** Implementation
  To help mitigate XSS attacks against the user's session cookie, set the session cookie to be HttpOnly. In browsers that support the HttpOnly feature (such as more recent versions of Internet Explorer and Firefox), this attribute can prevent the user's session cookie from being accessible to malicious client-side scripts that use document.cookie. This is not a complete solution, since HttpOnly is not supported by all browsers. More importantly, XMLHTTPRequest and other powerful browser technologies provide read access to HTTP headers, including the Set-Cookie header in which the HttpOnly flag is set.
  **Effectiveness:** Defense in Depth

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-79|Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

### Technologies

- Class: Web Based Often prevalence
- Name: Web Server Undetermined prevalence

## Observed Examples

- **Reference:** CVE-2001-0520
  Bypass filtering of SCRIPT tags using onload in BODY, href in A, BUTTON, INPUT, and others.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-0520

- **Reference:** CVE-2002-1493
  guestbook XSS in STYLE or IMG SRC attributes.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1493

- **Reference:** CVE-2002-1965
  Javascript in onerror attribute of IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1965

- **Reference:** CVE-2002-1495
  XSS in web-based email product via onmouseover event.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1495

- **Reference:** CVE-2002-1681
  XSS via script in <P> tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1681

- **Reference:** CVE-2004-1935
  Onload, onmouseover, and other events in an e-mail attachment.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1935

- **Reference:** CVE-2005-0945
  Onmouseover and onload events in img, link, and mail tags.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0945

- **Reference:** CVE-2003-1136
  Javascript in onmouseover attribute in e-mail address or URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-1136

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-243
- CAPEC-244
- CAPEC-588

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Observed_Example, Taxonomy_Mappings, Weakness_Ordinalities
- 2009-10-29 — CWE Content Team — MITRE: updated Relationships
- 2010-04-05 — CWE Content Team — MITRE: updated Description, Name, Related_Attack_Patterns
- 2010-06-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-03-29 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-05-03 — CWE Content Team — MITRE: updated Potential_Mitigations, Related_Attack_Patterns
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature
- 2019-06-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Detection_Factors, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Relationships
