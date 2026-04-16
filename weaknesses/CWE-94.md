---
_id: "CWE-94"
title: "Improper Control of Generation of Code ('Code Injection')"
related:
  - "[[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]"
  - "[[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]"
  - "[[CWE-913|Improper Control of Dynamically-Managed Code Resources]]"
abstraction: "Base"
structure: "Simple"
status: "Draft"
diagram: "/data/images/CWE-94-Diagram.png"
likelihood_of_exploit: "Medium"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_id: "CODE"
    entry_name: "Code Evaluation and Injection"
  -
    taxonomy_name: "ISA/IEC 62443"
    entry_id: "Part 4-2"
    entry_name: "Req CR 3.5"
  -
    taxonomy_name: "ISA/IEC 62443"
    entry_id: "Part 3-3"
    entry_name: "Req SR 3.5"
  -
    taxonomy_name: "ISA/IEC 62443"
    entry_id: "Part 4-1"
    entry_name: "Req SVV-1"
  -
    taxonomy_name: "ISA/IEC 62443"
    entry_id: "Part 4-1"
    entry_name: "Req SVV-3"
related_attack_patterns:
  -
    capec_id: "242"
  -
    capec_id: "35"
  -
    capec_id: "77"
references:
  - "[[REF-44|24 Deadly Sins of Software Security]]"
  - "[[REF-1372|How ast.literal_eval can cause memory exhaustion]]"
  - "[[REF-1373|ast - Abstract Syntax Trees]]"
---

## Description

The product constructs all or part of a code segment using externally-influenced input from an upstream component, but it does not neutralize or incorrectly neutralizes special elements that could modify the syntax or behavior of the intended code segment.

## Alternate Terms

- **Term:** Code Injection

## Common Consequences

- **Impact:** Bypass Protection Mechanism
  **Scope:** Access Control
  In some cases, injectable code controls authentication; this may lead to a remote vulnerability.

- **Impact:** Gain Privileges or Assume Identity
  **Scope:** Access Control
  Injected code can access resources that the attacker is directly prevented from accessing.

- **Impact:** Execute Unauthorized Code or Commands
  **Scope:** Integrity, Confidentiality, Availability
  When a product allows a user's input to contain code syntax, it might be possible for an attacker to craft the code in such a way that it will alter the intended control flow of the product. As a result, code injection can often result in the execution of arbitrary code. Code injection   attacks can also lead to loss of data integrity in nearly all cases, since the control-plane data injected is always incidental to data recall or writing.

- **Impact:** Hide Activities
  **Scope:** Non-Repudiation
  Often the actions performed by injected control code are unlogged.

## Detection Methods

- **Method:** Automated Static Analysis
  Automated static analysis, commonly referred to as Static Application Security Testing (SAST), can find some instances of this weakness by analyzing source code (or binary/compiled code) without having to execute it. Typically, this is done by building a model of data flow and control flow, then searching for potentially-vulnerable patterns that connect "sources" (origins of input) with "sinks" (destinations where the data interacts with external components, a lower layer such as the OS, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Architecture and Design
  Refactor your program so that you do not have to dynamically generate code.

- **Phase:** Architecture and Design
  Run your code in a "jail" or similar sandbox environment that enforces strict boundaries between the process and the operating system. This may effectively restrict which code can be executed by your product.

  Examples include the Unix chroot jail and AppArmor. In general, managed code may provide some protection.

  This may not be a feasible solution, and it only limits the impact to the operating system; the rest of your application may still be subject to compromise.

  Be careful to avoid CWE-243 and other weaknesses related to jails.

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, denylists can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.

  To reduce the likelihood of code injection, use stringent allowlists that limit which constructs are allowed. If you are dynamically constructing code that invokes a function, then verifying that the input is alphanumeric might be insufficient. An attacker might still be able to reference a dangerous function that you did not intend to allow, such as system(), exec(), or exit().

- **Phase:** Testing
  Use automated static analysis tools that target this type of weakness. Many modern techniques use data flow analysis to minimize the number of false positives. This is not a perfect solution, since 100% accuracy and coverage are not feasible.

- **Phase:** Testing
  Use dynamic tools and techniques that interact with the product using large test suites with many diverse inputs, such as fuzz testing (fuzzing), robustness testing, and fault injection. The product's operation may slow down, but it should not become unstable, crash, or generate incorrect results.

- **Phase:** Operation
  Run the code in an environment that performs automatic taint propagation and prevents any command execution that uses tainted variables, such as Perl's "-T" switch. This will force the program to perform validation steps that remove the taint, although you must be careful to correctly validate your inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184).

- **Phase:** Operation
  Run the code in an environment that performs automatic taint propagation and prevents any command execution that uses tainted variables, such as Perl's "-T" switch. This will force the program to perform validation steps that remove the taint, although you must be careful to correctly validate your inputs so that you do not accidentally mark dangerous inputs as untainted (see CWE-183 and CWE-184).

- **Phase:** Implementation
  For Python programs, it is frequently encouraged to use the ast.literal_eval() function instead of eval, since it is intentionally designed to avoid executing code. However, an adversary could still cause excessive memory or stack consumption via deeply nested structures [REF-1372], so the python documentation discourages use of ast.literal_eval() on untrusted data [REF-1373].
  **Effectiveness:** Discouraged Common Practice

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]
  **View:** [[CWE-1003|Weaknesses for Simplified Mapping of Published Vulnerabilities]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-913|Improper Control of Dynamically-Managed Code Resources]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

## Applicable Platforms

### Languages

- Class: Interpreted Sometimes prevalence

### Technologies

- Name: AI/ML Undetermined prevalence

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

### Example 2

edit-config.pl: This CGI script is used to modify settings in a configuration file.

**Example Code (Bad, Perl):**

```text
use CGI qw(:standard);

sub config_file_add_key {my ($fname, $key, $arg) = @_;

*# code to add a field/key to a file goes here*

}

sub config_file_set_key {my ($fname, $key, $arg) = @_;

*# code to set key to a particular file goes here*

}

sub config_file_delete_key {my ($fname, $key, $arg) = @_;

*# code to delete key from a particular file goes here*

}

sub handleConfigAction {my ($fname, $action) = @_;
my $key = param('key');
my $val = param('val');

*# this is super-efficient code, especially if you have to invoke*

*# any one of dozens of different functions!*

my $code = "config_file_$action_key(\$fname, \$key, \$val);";
eval($code);

}

$configfile = "/home/cwe/config.txt";
print header;
if (defined(param('action'))) {handleConfigAction($configfile, param('action'));

}
else {print "No action specified!\n";

}
```

**Example Code (Attack):**

```text
add_key(",","); system("/bin/ls");
```

**Example Code (Result):**

```text
config_file_add_key(",","); system("/bin/ls");
```

The script intends to take the 'action' parameter and invoke one of a variety of functions based on the value of that parameter - config_file_add_key(), config_file_set_key(), or config_file_delete_key(). It could set up a conditional to invoke each function separately, but eval() is a powerful way of doing the same thing in fewer lines of code, especially when a large number of functions or variables are involved. Unfortunately, in this case, the attacker can provide other values in the action parameter, such as:

This would produce the following string in handleConfigAction():

Any arbitrary Perl code could be added after the attacker has "closed off" the construction of the original function call, in order to prevent parsing errors from causing the malicious eval() to fail before the attacker's payload is activated. This particular manipulation would fail after the system() call, because the "_key(\$fname, \$key, \$val)" portion of the string would cause an error, but this is irrelevant to the attack because the payload has already been activated.

### Example 3

This simple python3 script asks a user to supply a comma-separated list of numbers as input and adds them together.

**Example Code (Bad, Python):**

```text
def main():
sum = 0

		    try:
numbers = eval(input("Enter a comma-separated list of numbers: "))

		    except SyntaxError:
print("Error: invalid input")

		      return

                    for num in numbers:
sum = sum + num

                    print(f"Sum of {numbers} = {sum}")

                  main()
```

**Example Code (Attack):**

```text
__import__('subprocess').getoutput('rm -r *')
```

**Example Code (Good, Python):**

```text
def main():
sum = 0

                    numbers = input("Enter a comma-separated list of numbers: ").split(",")

                    try:
for num in numbers:
sum = sum + int(num)

                      print(f"Sum of {numbers} = {sum}")

                    except ValueError:
print("Error: invalid input")

                  main()
```

The eval() function can take the user-supplied list and convert it into a Python list object, therefore allowing the programmer to use list comprehension methods to work with the data. However, if code is supplied to the eval() function, it will execute that code. For example, a malicious user could supply the following string:

This would delete all the files in the current directory. For this reason, it is not recommended to use eval() with untrusted input.

A way to accomplish this without the use of eval() is to apply an integer conversion on the input within a try/except block. If the user-supplied input is not numeric, this will raise a ValueError. By avoiding eval(), there is no opportunity for the input string to be executed as code.

An alternative, commonly-cited mitigation for this kind of weakness is to use the ast.literal_eval() function, since it is intentionally designed to avoid executing code. However, an adversary could still cause excessive memory or stack consumption via deeply nested structures [REF-1372], so the python documentation discourages use of ast.literal_eval() on untrusted data [REF-1373].

### Example 4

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

The code does not neutralize the value of the
	      file NR, e.g. by validating that NR only contains a
	      number (CWE-1284). The NR file is attacker controlled
	      because it originates from a pull request that produced
	      pr.zip.

The attacker could escape the existing
	      pr_number and create a new variable using a "\n"
	      (CWE-93) followed by any environment variable to be
	      added such as:

This would result in injecting and running
	      javascript code (CWE-94) on the workflow runner with
	      elevated privileges.

## Observed Examples

- **Reference:** CVE-2023-29374
  Math component in an LLM framework translates user input into a Python
  			   expression that is input into the Python exec() method, allowing code
  			   execution - one variant of a "prompt injection" attack.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2023-29374

- **Reference:** CVE-2024-5565
  Python-based library uses an LLM prompt containing user input to
  			   dynamically generate code that is then fed as input into the Python
  			   exec() method, allowing code execution - one variant of a "prompt
  			   injection" attack.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2024-5565

- **Reference:** CVE-2024-4181
  Framework for LLM applications allows eval injection via a crafted response from a hosting provider.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2024-4181

- **Reference:** CVE-2022-2054
  Python compiler uses eval() to execute malicious strings as Python code.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2022-2054

- **Reference:** CVE-2021-22204
  Chain: regex in EXIF processor code does not correctly determine where a string ends (CWE-625), enabling eval injection (CWE-95), as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-22204

- **Reference:** CVE-2020-8218
  "Code injection" in VPN product, as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-8218

- **Reference:** CVE-2008-5071
  Eval injection in PHP program.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-5071

- **Reference:** CVE-2002-1750
  Eval injection in Perl program.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1750

- **Reference:** CVE-2008-5305
  Eval injection in Perl program using an ID that should only contain hyphens and numbers.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-5305

- **Reference:** CVE-2002-1752
  Direct code injection into Perl eval function.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1752

- **Reference:** CVE-2002-1753
  Eval injection in Perl program.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2002-1753

- **Reference:** CVE-2005-1527
  Direct code injection into Perl eval function.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1527

- **Reference:** CVE-2005-2837
  Direct code injection into Perl eval function.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-2837

- **Reference:** CVE-2005-1921
  MFV. code injection into PHP eval statement using nested constructs that should not be nested.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-1921

- **Reference:** CVE-2005-2498
  MFV. code injection into PHP eval statement using nested constructs that should not be nested.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-2498

- **Reference:** CVE-2005-3302
  Code injection into Python eval statement from a field in a formatted file.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2005-3302

- **Reference:** CVE-2007-1253
  Eval injection in Python program.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2007-1253

- **Reference:** CVE-2001-1471
  chain: Resultant eval injection. An invalid value prevents initialization of variables, which can be modified by attacker and later injected into PHP eval statement.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2001-1471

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

## Weakness Ordinalities

- Primary
- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-137|Data Neutralization Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-752|2009 Top 25 - Risky Resource Management]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-991|SFP Secondary Cluster: Tainted Input to Environment]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1200|Weaknesses in the 2019 CWE Top 25 Most Dangerous Software Errors]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1350|Weaknesses in the 2020 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1387|Weaknesses in the 2022 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1425|Weaknesses in the 2023 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1430|Weaknesses in the 2024 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1435|Weaknesses in the 2025 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-635|Weaknesses Originally Used by NVD from 2008 to 2016]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed-with-Review

**Reason:** Frequent Misuse, Frequent Misinterpretation

**Rationale:** This entry is frequently misused for vulnerabilities with a technical impact of "code execution," which does not by itself indicate a root cause weakness, since dozens of weaknesses can enable code execution.

**Comments:** This weakness only applies when the product's functionality intentionally constructs all or part of a code segment. It could be that executing code could be the result of other weaknesses that do not involve the construction of code segments.

## Related Attack Patterns

- CAPEC-242
- CAPEC-35
- CAPEC-77

## References

- [[REF-44|24 Deadly Sins of Software Security]] — by Michael Howard, David LeBlanc, John Viega
- [[REF-1372|How ast.literal_eval can cause memory exhaustion]] — https://www.reddit.com/r/learnpython/comments/zmbhcf/how_astliteral_eval_can_cause_memory_exhaustion/ — (URL validated: 2023-11-03)
- [[REF-1373|ast - Abstract Syntax Trees]] — https://docs.python.org/3/library/ast.html#ast.literal_eval — (URL validated: 2023-11-03)

## Notes

- **Theoretical:** Injection problems encompass a wide variety of issues -- all mitigated in very different ways. For this reason, the most effective way to discuss these weaknesses is to note the distinct features that classify them as injection weaknesses. The most important issue to note is that all injection problems share one thing in common -- i.e., they allow for the injection of control plane data into the user-controlled data plane. This means that the execution of the process may be altered by sending code in through legitimate data channels, using no other mechanism. While buffer overflows, and many other flaws, involve the use of some further issue to gain execution, injection problems need only for the data to be parsed. The most classic instantiations of this category of weakness are SQL injection and format string vulnerabilities.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Time_of_Introduction
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Relationships, Research_Gaps, Taxonomy_Mappings
- 2009-01-12 — CWE Content Team — MITRE: updated Common_Consequences, Demonstrative_Examples, Description, Likelihood_of_Exploit, Name, Potential_Mitigations, Relationships
- 2009-03-10 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2009-05-27 — CWE Content Team — MITRE: updated Demonstrative_Examples, Name
- 2010-02-16 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2010-06-21 — CWE Content Team — MITRE: updated Description, Potential_Mitigations
- 2011-03-29 — CWE Content Team — MITRE: updated Name
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2012-05-11 — CWE Content Team — MITRE: updated Common_Consequences, Demonstrative_Examples, Observed_Examples, References, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-02-21 — CWE Content Team — MITRE: updated Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Relationships
- 2015-12-07 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Demonstrative_Examples, Modes_of_Introduction, Relationships
- 2019-06-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Type
- 2019-09-19 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2020-08-20 — CWE Content Team — MITRE: updated Relationships
- 2021-03-15 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2021-07-20 — CWE Content Team — MITRE: updated Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2022-04-28 — CWE Content Team — MITRE: updated Research_Gaps
- 2022-06-28 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2022-10-13 — CWE Content Team — MITRE: updated Observed_Examples
- 2023-01-31 — CWE Content Team — MITRE: updated Demonstrative_Examples, Description, Potential_Mitigations, Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated Demonstrative_Examples, Detection_Factors, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes, Relationships, Taxonomy_Mappings
- 2024-02-29 — CWE Content Team — MITRE (4.14, 2024-02-29): updated Demonstrative_Examples, Potential_Mitigations, References
- 2024-07-16 — CWE Content Team — MITRE (4.15, 2024-07-16): updated Applicable_Platforms, Observed_Examples
- 2024-11-19 — CWE Content Team — MITRE (4.16, 2024-11-19): updated Mapping_Notes, Relationships
- 2025-04-03 — CWE Content Team — MITRE (4.17, 2025-04-03): updated Alternate_Terms, Common_Consequences, Description, Diagram, Theoretical_Notes
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Demonstrative_Examples, Relationships, Weakness_Ordinalities
