---
_id: "CWE-84"
title: "Improper Neutralization of Encoded URI Schemes in a Web Page"
related:
  - "[[CWE-79|Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')]]"
abstraction: "Variant"
structure: "Simple"
status: "Draft"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "XSS using Script Via Encoded URI Schemes"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted input to command"
---

## Description

The web application improperly neutralizes user-controlled input for executable script disguised with URI encodings.

## Common Consequences

- **Impact:** Unexpected State
  **Scope:** Integrity

## Potential Mitigations

- **Phase:** Implementation
  Resolve all URIs to absolute or canonical representations before processing.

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

- Class: Web Based Undetermined prevalence
- Name: Web Server Undetermined prevalence

## Observed Examples

- **Reference:** CVE-2005-0563
  Cross-site scripting (XSS) vulnerability in Microsoft Outlook Web Access (OWA) component in Exchange Server 5.5 allows remote attackers to inject arbitrary web script or HTML via an email message with an encoded javascript: URL ("jav&#X41sc&#0010;ript:") in an IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0563

- **Reference:** CVE-2005-2276
  Cross-site scripting (XSS) vulnerability in Novell Groupwise WebAccess 6.5 before July 11, 2005 allows remote attackers to inject arbitrary web script or HTML via an e-mail message with an encoded javascript URI (e.g. "j&#X41vascript" in an IMG tag).
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-2276

- **Reference:** CVE-2005-0692
  Encoded script within BBcode IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-0692

- **Reference:** CVE-2002-0117
  Encoded "javascript" in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0117

- **Reference:** CVE-2002-0118
  Encoded "javascript" in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-0118

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Variant level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings, Weakness_Ordinalities
- 2010-04-05 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2010-06-21 — CWE Content Team — MITRE: updated Description, Name, Potential_Mitigations
- 2011-03-29 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-06-27 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-02-21 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-05-03 — CWE Content Team — MITRE: updated Potential_Mitigations, Related_Attack_Patterns
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature
- 2019-06-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms
