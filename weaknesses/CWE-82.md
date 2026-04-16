---
_id: "CWE-82"
title: "Improper Neutralization of Script in Attributes of IMG Tags in a Web Page"
related:
  - "[[CWE-83|Improper Neutralization of Script in Attributes in a Web Page]]"
abstraction: "Variant"
structure: "Simple"
status: "Incomplete"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "Script in IMG tags"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted input to command"
---

## Description

The web application does not neutralize or incorrectly neutralizes scripting elements within attributes of HTML IMG tags, such as the src attribute.

## Extended Description

Attackers can embed XSS exploits into the values for IMG attributes (e.g. SRC) that is streamed and then executed in a victim's browser. Note that when the page is loaded into a user's browsers, the exploit will automatically execute.

## Common Consequences

- **Impact:** Read Application Data, Execute Unauthorized Code or Commands
  **Scope:** Confidentiality, Integrity, Availability

## Potential Mitigations

- **Phase:** Implementation
  Use and specify an output encoding that can be handled by the downstream component that is reading the output. Common encodings include ISO-8859-1, UTF-7, and UTF-8. When an encoding is not specified, a downstream component may choose a different encoding, either by assuming a default encoding or automatically inferring which encoding is being used, which can be erroneous. When the encodings are inconsistent, the downstream component might treat some character or byte sequences as special, even if they are not special in the original encoding. Attackers might then be able to exploit this discrepancy and conduct injection attacks; they even might be able to bypass protection mechanisms that assume the original encoding is also being used by the downstream component.

  The problem of inconsistent output encodings often arises in web pages. If an encoding is not specified in an HTTP header, web browsers often guess about which encoding is being used. This can open up the browser to subtle XSS attacks.

- **Phase:** Implementation
  To help mitigate XSS attacks against the user's session cookie, set the session cookie to be HttpOnly. In browsers that support the HttpOnly feature (such as more recent versions of Internet Explorer and Firefox), this attribute can prevent the user's session cookie from being accessible to malicious client-side scripts that use document.cookie. This is not a complete solution, since HttpOnly is not supported by all browsers. More importantly, XMLHTTPRequest and other powerful browser technologies provide read access to HTTP headers, including the Set-Cookie header in which the HttpOnly flag is set.
  **Effectiveness:** Defense in Depth

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-83|Improper Neutralization of Script in Attributes in a Web Page]]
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

- **Reference:** CVE-2006-3211
  Stored XSS in a guestbook application using a javascript: URI in a bbcode img tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2006-3211

- **Reference:** CVE-2002-1649
  javascript URI scheme in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1649

- **Reference:** CVE-2002-1803
  javascript URI scheme in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1803

- **Reference:** CVE-2002-1804
  javascript URI scheme in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1804

- **Reference:** CVE-2002-1805
  javascript URI scheme in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1805

- **Reference:** CVE-2002-1806
  javascript URI scheme in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1806

- **Reference:** CVE-2002-1807
  javascript URI scheme in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1807

- **Reference:** CVE-2002-1808
  javascript URI scheme in IMG tag.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1808

## Weakness Ordinalities

- Resultant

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
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2009-05-27 — CWE Content Team — MITRE: updated Description, Name
- 2009-10-29 — CWE Content Team — MITRE: updated Relationships
- 2009-12-28 — CWE Content Team — MITRE: updated Observed_Examples
- 2010-06-21 — CWE Content Team — MITRE: updated Description, Name, Potential_Mitigations
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2017-05-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Applicable_Platforms, Weakness_Ordinalities
