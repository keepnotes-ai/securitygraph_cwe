---
_id: "CWE-93"
title: "Improper Neutralization of CRLF Sequences ('CRLF Injection')"
related:
  - "[[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]"
  - "[[CWE-117|Improper Output Neutralization for Logs]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
diagram: "/data/images/CWE-93-Diagram.png"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "CRLF Injection"
  -
    taxonomy_name: "OWASP Top Ten 2007"
    entry_id: "A2"
    entry_name: "Injection Flaws"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "WASC"
    entry_id: "24"
    entry_name: "HTTP Request Splitting"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted input to command"
related_attack_patterns:
  -
    capec_id: "15"
  -
    capec_id: "81"
references:
  - "[[REF-928|CRLF Injection]]"
  - "[[REF-1456|CRLF Injection]]"
  - "[[REF-1457|CRLF injection]]"
---

## Description

The product uses CRLF (carriage return line feeds) as a special element, e.g. to separate lines or records, but it does not neutralize or incorrectly neutralizes CRLF sequences from inputs.

## Common Consequences

- **Impact:** Modify Application Data
  **Scope:** Integrity

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Implementation
  Avoid using CRLF as a special sequence.

- **Phase:** Implementation
  Appropriately filter or quote CRLF sequences in user-controlled input.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** CanPrecede
  **Target:** [[CWE-117|Improper Output Neutralization for Logs]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence

## Demonstrative Examples

### Example 1

The following code segment reads the name of the author of a weblog entry, author, from an HTTP request and sets it in a cookie header of an HTTP response.

**Example Code (Bad, Java):**

```text
String author = request.getParameter(AUTHOR_PARAM);
...
Cookie cookie = new Cookie("author", author);
cookie.setMaxAge(cookieExpiration);
response.addCookie(cookie);
```

**Example Code (Result):**

```text
HTTP/1.1 200 OK
...
Set-Cookie: author=Jane Smith
...
```

**Example Code (Attack):**

```text
Wiley Hacker\r\nHTTP/1.1 200 OK\r\n
```

**Example Code (Result):**

```text
HTTP/1.1 200 OK
...
Set-Cookie: author=Wiley Hacker
HTTP/1.1 200 OK
...
```

Assuming a string consisting of standard alpha-numeric characters, such as "Jane Smith", is submitted in the request the HTTP response including this cookie might take the following form:

However, because the value of the cookie is composed of unvalidated user input, the response will only maintain this form if the value submitted for AUTHOR_PARAM does not contain any CR and LF characters. If an attacker submits a malicious string, such as

then the HTTP response would be split into two responses of the following form:

The second response is completely controlled by the attacker and can be constructed with any header and body content desired. The ability to construct arbitrary HTTP responses permits a variety of resulting attacks, including:

- cross-user defacement
- web and browser cache poisoning
- cross-site scripting
- page hijacking

### Example 2

The following code is a workflow job written
	      using YAML. The code attempts to download pull request
	      artifacts, unzip from the artifact called pr.zip and
	      extract the value of the file NR into a variable
	      "pr_number" that will be used later in another job.  It
	      attempts to create a github workflow environment
	      variable, writing to $GITHUB_ENV. The environment
	      variable value is retrieved from an external
	      resource.

**Example Code (Bad, Other):**

```text
name: Deploy Preview

		jobs:
deploy:
runs-on: ubuntu-latest

		    steps:
- name: 'Download artifact'

		      uses: actions/github-script

		      with:
script: |
var artifacts = await github.actions.listWorkflowRunArtifacts({
owner: context.repo.owner,

			    repo: context.repo.repo,

			    run_id: ${{ github.event.workflow_run.id }},

			  });

			  var matchPrArtifact = artifacts.data.artifacts.filter((artifact) => {
return artifact.name == "pr"

			  })[0];

			  var downloadPr = await github.actions.downloadArtifact({
owner: context.repo.owner,

			    repo: context.repo.repo,

			    artifact_id: matchPrArtifact.id,

			    archive_format: 'zip',

			  });

			  var fs = require('fs');

			  fs.writeFileSync('${{github.workspace}}/pr.zip', Buffer.from(downloadPr.data));

		      - run: |
unzip pr.zip

			echo "pr_number=$(cat NR)" >> $GITHUB_ENV
```

**Example Code (Attack):**

```text
\nNODE_OPTIONS="--experimental-modules --experiments-loader=data:text/javascript,console.log('injected code');//"
```

**Example Code (Good, Other):**

```text
The code could be modified to validate that the NR
		file only contains a numeric value, or the code could
		retrieve the PR number from a more trusted source.
```

The code does not neutralize the value of the file NR, which is attacker controlled because
	      it originates from a pull request that produced pr.zip.

The attacker could escape the existing
	      pr_number and create a new variable using a "\n"
	      (CWE-93) followed by any environment variable to be
	      added such as:

This would result in injecting and running
	      javascript code (CWE-94) on the workflow runner with
	      elevated privileges.

### Example 3

If user input data that eventually makes it to a log message isn't checked for CRLF characters, it may be possible for an attacker to forge entries in a log file.

**Example Code (Bad, Java):**

```text
logger.info("User's street address: " + request.getParameter("streetAddress"));
```

## Observed Examples

- **Reference:** CVE-2002-1771
  CRLF injection enables spam proxy (add mail headers) using email address or name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1771

- **Reference:** CVE-2002-1783
  CRLF injection in API function arguments modify headers for outgoing requests.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1783

- **Reference:** CVE-2004-1513
  Spoofed entries in web server log file via carriage returns
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1513

- **Reference:** CVE-2006-4624
  Chain: inject fake log entries with fake timestamps using CRLF injection
  **Link:** https://www.cve.org/CVERecord?id=CVE-2006-4624

- **Reference:** CVE-2005-1951
  Chain: Application accepts CRLF in an object ID, allowing HTTP response splitting.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1951

- **Reference:** CVE-2004-1687
  Chain: HTTP response splitting via CRLF in parameter related to URL.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-1687

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-137|Data Neutralization Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-713|OWASP Top Ten 2007 Category A2 - Injection Flaws]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-15
- CAPEC-81

## References

- [[REF-928|CRLF Injection]] — by Ulf Harnhammar — http://marc.info/?l=bugtraq&m=102088154213630&w=2
- [[REF-1456|CRLF Injection]] — by Imperva — https://www.imperva.com/learn/application-security/crlf-injection// — (URL validated: 2025-02-21)
- [[REF-1457|CRLF injection]] — by R00tendo — https://medium.com/@R00tendo/crlf-injection-ae26521c5e4c — (URL validated: 2025-02-21)

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Sean Eidemiller — Cigital: added/updated demonstrative examples
- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings, Weakness_Ordinalities
- 2009-03-10 — CWE Content Team — MITRE: updated References
- 2009-05-27 — CWE Content Team — MITRE: updated Name
- 2009-10-29 — CWE Content Team — MITRE: updated Other_Notes
- 2009-12-28 — CWE Content Team — MITRE: updated Likelihood_of_Exploit
- 2010-02-16 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Taxonomy_Mappings
- 2010-04-05 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2010-06-21 — CWE Content Team — MITRE: updated Description, Name
- 2011-03-29 — CWE Content Team — MITRE: updated Description
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2015-12-07 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Causal_Nature, Likelihood_of_Exploit, Modes_of_Introduction, References, Relationships
- 2019-06-20 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2022-04-28 — CWE Content Team — MITRE: updated Research_Gaps
- 2023-01-31 — CWE Content Team — MITRE: updated Description
- 2023-04-27 — CWE Content Team — MITRE: updated Detection_Factors, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes
- 2024-11-19 — CWE Content Team — MITRE (4.16, 2024-11-19): updated Demonstrative_Examples
- 2025-04-03 — CWE Content Team — MITRE (4.17, 2025-04-03): updated Diagram, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Demonstrative_Examples, Relationships
