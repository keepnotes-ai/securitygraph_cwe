---
_id: "CWE-89"
title: "Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')"
related:
  - "[[CWE-943|Improper Neutralization of Special Elements in Data Query Logic]]"
  - "[[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]"
abstraction: "Base"
structure: "Simple"
status: "Stable"
diagram: "/data/images/CWE-89-Diagram.png"
likelihood_of_exploit: "High"
taxonomy_mappings:
  -
    taxonomy_name: "PLOVER"
    entry_name: "SQL injection"
  -
    taxonomy_name: "7 Pernicious Kingdoms"
    entry_name: "SQL Injection"
  -
    taxonomy_name: "CLASP"
    entry_name: "SQL injection"
  -
    taxonomy_name: "OWASP Top Ten 2007"
    entry_id: "A2"
    entry_name: "Injection Flaws"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "OWASP Top Ten 2004"
    entry_id: "A1"
    entry_name: "Unvalidated Input"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "OWASP Top Ten 2004"
    entry_id: "A6"
    entry_name: "Injection Flaws"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "WASC"
    entry_id: "19"
    entry_name: "SQL Injection"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP24"
    entry_name: "Tainted input to command"
  -
    taxonomy_name: "OMG ASCSM"
    entry_id: "ASCSM-CWE-89"
  -
    taxonomy_name: "SEI CERT Oracle Coding Standard for Java"
    entry_id: "IDS00-J"
    entry_name: "Prevent SQL injection"
    mapping_fit: "Exact"
related_attack_patterns:
  -
    capec_id: "108"
  -
    capec_id: "109"
  -
    capec_id: "110"
  -
    capec_id: "470"
  -
    capec_id: "66"
  -
    capec_id: "7"
references:
  - "[[REF-1460|NT Web Technology Vulnerabilities]]"
  - "[[REF-44|24 Deadly Sins of Software Security]]"
  - "[[REF-7|Writing Secure Code]]"
  - "[[REF-867|SQL Injection Prevention Cheat Sheet]]"
  - "[[REF-868|SQL Injection Attacks by Example]]"
  - "[[REF-869|SQL Injection Cheat Sheet]]"
  - "[[REF-870|The Database Hacker's Handbook: Defending Database Servers]]"
  - "[[REF-871|The Oracle Hacker's Handbook: Hacking and Defending Oracle]]"
  - "[[REF-872|SQL Injection]]"
  - "[[REF-873|SQL Injection Attack]]"
  - "[[REF-874|Giving SQL Injection the Respect it Deserves]]"
  - "[[REF-875|Top 25 Series - Rank 2 - SQL Injection]]"
  - "[[REF-76|Least Privilege]]"
  - "[[REF-62|The Art of Software Security Assessment]]"
  - "[[REF-62|The Art of Software Security Assessment]]"
  - "[[REF-962|Automated Source Code Security Measure (ASCSM)]]"
  - "[[REF-1447|Secure by Design Alert: Eliminating SQL Injection Vulnerabilities in Software]]"
  - "[[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]]"
  - "[[REF-1481|D3FEND: Application Layer Firewall]]"
  - "[[REF-1482|D3FEND: D3-TL Trusted Library]]"
---

## Description

The product constructs all or part of an SQL command using externally-influenced input from an upstream component, but it does not neutralize or incorrectly neutralizes special elements that could modify the intended SQL command when it is sent to a downstream component. Without sufficient removal or quoting of SQL syntax in user-controllable inputs, the generated SQL query can cause those inputs to be interpreted as SQL instead of ordinary user data.

## Alternate Terms

- **Term:** SQL injection
  a common attack-oriented phrase

- **Term:** SQLi
  a common abbreviation for "SQL injection"

## Common Consequences

- **Impact:** Execute Unauthorized Code or Commands
  **Scope:** Confidentiality, Integrity, Availability
  Adversaries could execute system commands, typically by changing the SQL statement to redirect output to a file that can then be executed.

- **Impact:** Read Application Data
  **Scope:** Confidentiality
  Since SQL databases generally hold sensitive data, loss of confidentiality is a frequent problem with SQL injection vulnerabilities.

- **Impact:** Gain Privileges or Assume Identity, Bypass Protection Mechanism
  **Scope:** Authentication
  If poor SQL commands are used to check user names and passwords or perform other kinds of authentication, it may be possible to connect to the product as another user with no previous knowledge of the password.

- **Impact:** Bypass Protection Mechanism
  **Scope:** Access Control
  If authorization information is held in a SQL database, it may be possible to change this information through the successful exploitation of a SQL injection vulnerability.

- **Impact:** Modify Application Data
  **Scope:** Integrity
  Just as it may be possible to read sensitive information, it is also possible to modify or even delete this information with a SQL injection attack.

## Detection Methods

- **Method:** Automated Static Analysis
  This weakness can often be detected using automated static analysis tools. Many modern tools use data flow analysis or constraint-based techniques to minimize the number of false positives.

  Automated static analysis might not be able to recognize when proper input validation is being performed, leading to false positives - i.e., warnings that do not have any security consequences or do not require any code changes.

  Automated static analysis might not be able to detect the usage of custom API functions or third-party libraries that indirectly invoke SQL commands, leading to false negatives - especially if the API/library code is not available for analysis.

- **Method:** Automated Dynamic Analysis
  This weakness can be detected using dynamic tools and techniques that interact with the software using large test suites with many diverse inputs, such as fuzz testing (fuzzing), robustness testing, and fault injection. The software's operation may slow down, but it should not become unstable, crash, or generate incorrect results.
  **Effectiveness:** Moderate

- **Method:** Manual Analysis
  Manual analysis can be useful for finding this weakness, but it might not achieve desired code coverage within limited time constraints. This becomes difficult for weaknesses that must be considered for all inputs, since the attack surface can be too large.

- **Method:** Automated Static Analysis - Binary or Bytecode
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Bytecode Weakness Analysis - including disassembler + source code weakness analysis
  - Binary Weakness Analysis - including disassembler + source code weakness analysis
  **Effectiveness:** High

- **Method:** Dynamic Analysis with Automated Results Interpretation
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Database Scanners

  Cost effective for partial coverage:

  - Web Application Scanner
  - Web Services Scanner
  **Effectiveness:** High

- **Method:** Dynamic Analysis with Manual Results Interpretation
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Fuzz Tester
  - Framework-based Fuzzer
  **Effectiveness:** SOAR Partial

- **Method:** Manual Static Analysis - Source Code
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Manual Source Code Review (not inspections)

  Cost effective for partial coverage:

  - Focused Manual Spotcheck - Focused manual analysis of source
  **Effectiveness:** High

- **Method:** Automated Static Analysis - Source Code
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Source code Weakness Analyzer
  - Context-configured Source Code Weakness Analyzer
  **Effectiveness:** High

- **Method:** Architecture or Design Review
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Formal Methods / Correct-By-Construction

  Cost effective for partial coverage:

  - Inspection (IEEE 1028 standard) (can apply to requirements, design, source code, etc.)
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Architecture and Design
  Use a vetted library or framework that does not allow this weakness to occur or provides constructs that make this weakness easier to avoid [REF-1482].

  For example, consider using persistence layers such as Hibernate or Enterprise Java Beans, which can provide significant protection against SQL injection if used properly.

- **Phase:** Architecture and Design
  If available, use structured mechanisms that automatically enforce the separation between data and code. These mechanisms may be able to provide the relevant quoting, encoding, and validation automatically, instead of relying on the developer to provide this capability at every point where output is generated.

  Process SQL queries using prepared statements, parameterized queries, or stored procedures. These features should accept parameters or variables and support strong typing. Do not dynamically construct and execute query strings within these features using "exec" or similar functionality, since this may re-introduce the possibility of SQL injection. [REF-867]

- **Phase:** Architecture and Design, Operation
  Run your code using the lowest privileges that are required to accomplish the necessary tasks [REF-76]. If possible, create isolated accounts with limited privileges that are only used for a single task. That way, a successful attack will not immediately give the attacker access to the rest of the software or its environment. For example, database applications rarely need to run as the database administrator, especially in day-to-day operations.

  Specifically, follow the principle of least privilege when creating user accounts to a SQL database. The database users should only have the minimum privileges necessary to use their account. If the requirements of the system indicate that a user can read and modify their own data, then limit their privileges so they cannot read/write others' data. Use the strictest permissions possible on all database objects, such as execute-only for stored procedures.

- **Phase:** Architecture and Design
  For any security checks that are performed on the client side, ensure that these checks are duplicated on the server side, in order to avoid CWE-602. Attackers can bypass the client-side checks by modifying values after the checks have been performed, or by changing the client to remove the client-side checks entirely. Then, these modified values would be submitted to the server.

- **Phase:** Implementation
  While it is risky to use dynamically-generated query strings, code, or commands that mix control and data together, sometimes it may be unavoidable. Properly quote arguments and escape any special characters within those arguments. The most conservative approach is to escape or filter all characters that do not pass an extremely strict allowlist (such as everything that is not alphanumeric or white space). If some special characters are still needed, such as white space, wrap each argument in quotes after the escaping/filtering step. Be careful of argument injection (CWE-88).

  Instead of building a new implementation, such features may be available in the database or programming language. For example, the Oracle DBMS_ASSERT package can check or enforce that parameters have certain properties that make them less vulnerable to SQL injection. For MySQL, the mysql_real_escape_string() API function is available in both C and PHP.

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, denylists can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.

  When constructing SQL query strings, use stringent allowlists that limit the character set based on the expected value of the parameter in the request. This will indirectly limit the scope of an attack, but this technique is less important than proper output encoding and escaping.

  Note that proper output encoding, escaping, and quoting is the most effective solution for preventing SQL injection, although input validation may provide some defense-in-depth. This is because it effectively limits what will appear in output. Input validation will not always prevent SQL injection, especially if you are required to support free-form text fields that could contain arbitrary characters. For example, the name "O'Reilly" would likely pass the validation step, since it is a common last name in the English language. However, it cannot be directly inserted into the database because it contains the "'" apostrophe character, which would need to be escaped or otherwise handled. In this case, stripping the apostrophe might reduce the risk of SQL injection, but it would produce incorrect behavior because the wrong name would be recorded.

  When feasible, it may be safest to disallow meta-characters entirely, instead of escaping them. This will provide some defense in depth. After the data is entered into the database, later processes may neglect to escape meta-characters before use, and you may not have control over those processes.

- **Phase:** Architecture and Design
  When the set of acceptable objects, such as filenames or URLs, is limited or known, create a mapping from a set of fixed input values (such as numeric IDs) to the actual filenames or URLs, and reject all other inputs.

- **Phase:** Implementation
  Ensure that error messages only contain minimal details that are useful to the intended audience and no one else. The messages need to strike the balance between being too cryptic (which can confuse users) or being too detailed (which may reveal more than intended). The messages should not reveal the methods that were used to determine the error. Attackers can use detailed information to refine or optimize their original attack, thereby increasing their chances of success.

  If errors must be captured in some detail, record them in log messages, but consider what could occur if the log messages can be viewed by attackers. Highly sensitive information such as passwords should never be saved to log files.

  Avoid inconsistent messaging that might accidentally tip off an attacker about internal state, such as whether a user account exists or not.

  In the context of SQL Injection, error messages revealing the structure of a SQL query can help attackers tailor successful attack strings.

- **Phase:** Operation
  Use an application firewall that can detect attacks against this weakness. It can be beneficial in cases in which the code cannot be fixed (because it is controlled by a third party), as an emergency prevention measure while more comprehensive software assurance measures are applied, or to provide defense in depth  [REF-1481.
  **Effectiveness:** Moderate
  **Effectiveness Notes:** An application firewall might not cover all possible input vectors. In addition, attack techniques might be available to bypass the protection mechanism, such as using malformed inputs that can still be processed by the component that receives those inputs. Depending on functionality, an application firewall might inadvertently reject or modify legitimate requests. Finally, some manual effort may be required for customization.

- **Phase:** Operation, Implementation
  When using PHP, configure the application so that it does not use register_globals. During implementation, develop the application so that it does not rely on this feature, but be wary of implementing a register_globals emulation that is subject to weaknesses such as CWE-95, CWE-621, and similar issues.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-943|Improper Neutralization of Special Elements in Data Query Logic]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** ChildOf
  **Target:** [[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]
  **View:** [[CWE-1003|Weaknesses for Simplified Mapping of Published Vulnerabilities]]
  **Ordinal:** Primary

## Modes Of Introduction

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

- **Phase:** Implementation
  This weakness typically appears in data-rich applications that save user inputs in a database.

## Applicable Platforms

### Languages

- Class: Not Language-Specific Undetermined prevalence
- Name: SQL Often prevalence

### Technologies

- Name: Database Server Undetermined prevalence

## Demonstrative Examples

### Example 1

In 2008, a large number of web servers were compromised using the same SQL injection attack string. This single string worked against many different programs. The SQL injection was then used to modify the web sites to serve malicious code.

### Example 2

The following code dynamically constructs and executes a SQL query that searches for items matching a specified name. The query restricts the items displayed to those where owner matches the user name of the currently-authenticated user.

**Example Code (Bad, C#):**

```text
...
string userName = ctx.getAuthenticatedUserName();
string query = "SELECT * FROM items WHERE owner = '" + userName + "' AND itemname = '" + ItemName.Text + "'";
sda = new SqlDataAdapter(query, conn);
DataTable dt = new DataTable();
sda.Fill(dt);
...
```

**Example Code (Informative):**

```text
SELECT * FROM items WHERE owner = <userName> AND itemname = <itemName>;
```

**Example Code (Attack):**

```text
name' OR 'a'='a
```

**Example Code (Attack):**

```text
SELECT * FROM items WHERE owner = 'wiley' AND itemname = 'name' OR 'a'='a';
```

**Example Code (Attack):**

```text
OR 'a'='a
```

**Example Code (Attack):**

```text
SELECT * FROM items;
```

The query that this code intends to execute follows:

However, because the query is constructed dynamically by concatenating a constant base query string and a user input string, the query only behaves correctly if itemName does not contain a single-quote character. If an attacker with the user name wiley enters the string:

for itemName, then the query becomes the following:

The addition of the:

condition causes the WHERE clause to always evaluate to true, so the query becomes logically equivalent to the much simpler query:

This simplification of the query allows the attacker to bypass the requirement that the query only return items owned by the authenticated user; the query now returns all entries stored in the items table, regardless of their specified owner.

### Example 3

This example examines the effects of a different malicious value passed to the query constructed and executed in the previous example.

**Example Code (Attack):**

```text
name'; DELETE FROM items; --
```

**Example Code (Attack, SQL):**

```text
SELECT * FROM items WHERE owner = 'wiley' AND itemname = 'name';
DELETE FROM items;
*--'*
```

**Example Code (Attack):**

```text
name'; DELETE FROM items; SELECT * FROM items WHERE 'a'='a
```

**Example Code (Attack):**

```text
SELECT * FROM items WHERE owner = 'wiley' AND itemname = 'name';
DELETE FROM items;
SELECT * FROM items WHERE 'a'='a';
```

**Example Code (Bad, SQL):**

```text
procedure get_item ( itm_cv IN OUT ItmCurTyp, usr in varchar2, itm in varchar2)
is open itm_cv for
' SELECT * FROM items WHERE ' || 'owner = '|| usr || ' AND itemname = ' || itm || ';
end get_item;
```

If an attacker with the user name wiley enters the string:

for itemName, then the query becomes the following two queries:

Many database servers, including Microsoft(R) SQL Server 2000, allow multiple SQL statements separated by semicolons to be executed at once. While this attack string results in an error on Oracle and other database servers that do not allow the batch-execution of statements separated by semicolons, on databases that do allow batch execution, this type of attack allows the attacker to execute arbitrary commands against the database.

Notice the trailing pair of hyphens (--), which specifies to most database servers that the remainder of the statement is to be treated as a comment and not executed. In this case the comment character serves to remove the trailing single-quote left over from the modified query. On a database where comments are not allowed to be used in this way, the general attack could still be made effective using a trick similar to the one shown in the previous example.

If an attacker enters the string

Then the following three valid statements will be created:

One traditional approach to preventing SQL injection attacks is to handle them as an input validation problem and either accept only characters from an allowlist of safe values or identify and escape a denylist of potentially malicious values. Allowlists can be a very effective means of enforcing strict input validation rules, but parameterized SQL statements require less maintenance and can offer more guarantees with respect to security. As is almost always the case, denylisting is riddled with loopholes that make it ineffective at preventing SQL injection attacks. For example, attackers can:

- Target fields that are not quoted
- Find ways to bypass the need for certain escaped meta-characters
- Use stored procedures to hide the injected meta-characters.

Manually escaping characters in input to SQL queries can help, but it will not make your application secure from SQL injection attacks.

Another solution commonly proposed for dealing with SQL injection attacks is to use stored procedures. Although stored procedures prevent some types of SQL injection attacks, they do not protect against many others. For example, the following PL/SQL procedure is vulnerable to the same SQL injection attack shown in the first example.

Stored procedures typically help prevent SQL injection attacks by limiting the types of statements that can be passed to their parameters. However, there are many ways around the limitations and many interesting statements that can still be passed to stored procedures. Again, stored procedures can prevent some exploits, but they will not make your application secure against SQL injection attacks.

### Example 4

MS SQL has a built in function that enables shell command execution. An SQL injection in such a context could be disastrous. For example, a query of the form:

**Example Code (Bad, SQL):**

```text
SELECT ITEM,PRICE FROM PRODUCT WHERE ITEM_CATEGORY='$user_input' ORDER BY PRICE
```

**Example Code (Attack):**

```text
'; exec master..xp_cmdshell 'dir' --
```

**Example Code (Attack):**

```text
SELECT ITEM,PRICE FROM PRODUCT WHERE ITEM_CATEGORY=''; exec master..xp_cmdshell 'dir' --' ORDER BY PRICE
```

Where $user_input is taken from an untrusted source.

If the user provides the string:

The query will take the following form:

Now, this query can be broken down into:

1. a first SQL query: SELECT ITEM,PRICE FROM PRODUCT WHERE ITEM_CATEGORY='';
2. a second SQL query, which executes the dir command in the shell: exec master..xp_cmdshell 'dir'
3. an MS SQL comment: --' ORDER BY PRICE

As can be seen, the malicious input changes the semantics of the query into a query, a shell command execution and a comment.

### Example 5

This code intends to print a message summary given the message ID.

**Example Code (Bad, PHP):**

```text
$id = $_COOKIE["mid"];
mysql_query("SELECT MessageID, Subject FROM messages WHERE MessageID = '$id'");
```

**Example Code (Attack):**

```text
1432' or '1' = '1
```

**Example Code (Result):**

```text
SELECT MessageID, Subject FROM messages WHERE MessageID = '1432' or '1' = '1'
```

**Example Code (Good, PHP):**

```text
$id = intval($_COOKIE["mid"]);
mysql_query("SELECT MessageID, Subject FROM messages WHERE MessageID = '$id'");
```

The programmer may have skipped any input validation on $id under the assumption that attackers cannot modify the cookie. However, this is easy to do with custom client code or even in the web browser.

While $id is wrapped in single quotes in the call to mysql_query(), an attacker could simply change the incoming mid cookie to:

This would produce the resulting query:

Not only will this retrieve message number 1432, it will retrieve all other messages.

In this case, the programmer could apply a simple modification to the code to eliminate the SQL injection:

However, if this code is intended to support multiple users with different message boxes, the code might also need an access control check (CWE-285) to ensure that the application user has the permission to see that message.

### Example 6

This example attempts to take a last name provided by a user and enter it into a database.

**Example Code (Bad, Perl):**

```text
$userKey = getUserID();
$name = getUserInput();

*# ensure only letters, hyphens and apostrophe are allowed*
$name = allowList($name, "^a-zA-z'-$");
$query = "INSERT INTO last_names VALUES('$userKey', '$name')";
```

While the programmer applies an allowlist to the user input, it has shortcomings. First of all, the user is still allowed to provide hyphens, which are used as comment structures in SQL. If a user specifies "--" then the remainder of the statement will be treated as a comment, which may bypass security logic. Furthermore, the allowlist permits the apostrophe, which is also a data / command separator in SQL. If a user supplies a name with an apostrophe, they may be able to alter the structure of the whole statement and even change control flow of the program, possibly accessing or modifying confidential information. In this situation, both the hyphen and apostrophe are legitimate characters for a last name and permitting them is required. Instead, a programmer may want to use a prepared statement or apply an encoding routine to the input to prevent any data / directive misinterpretations.

## Observed Examples

- **Reference:** CVE-2024-6847
  SQL injection in AI chatbot via a conversation message
  **Link:** https://www.cve.org/CVERecord?id=CVE-2024-6847

- **Reference:** CVE-2025-26794
  SQL injection in e-mail agent through SQLite integration
  **Link:** https://www.cve.org/CVERecord?id=CVE-2025-26794

- **Reference:** CVE-2023-32530
  SQL injection in security product dashboard using crafted certificate fields
  **Link:** https://www.cve.org/CVERecord?id=CVE-2023-32530

- **Reference:** CVE-2021-42258
  SQL injection in time and billing software, as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-42258

- **Reference:** CVE-2021-27101
  SQL injection in file-transfer system via a crafted Host header, as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-27101

- **Reference:** CVE-2020-12271
  SQL injection in firewall product's admin interface or user portal, as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-12271

- **Reference:** CVE-2019-3792
  An automation system written in Go contains an API that is vulnerable to SQL injection allowing the attacker to read privileged data.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2019-3792

- **Reference:** CVE-2004-0366
  chain: SQL injection in library intended for database authentication allows SQL injection and authentication bypass.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2004-0366

- **Reference:** CVE-2008-2790
  SQL injection through an ID that was supposed to be numeric.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-2790

- **Reference:** CVE-2008-2223
  SQL injection through an ID that was supposed to be numeric.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-2223

- **Reference:** CVE-2007-6602
  SQL injection via user name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2007-6602

- **Reference:** CVE-2008-5817
  SQL injection via user name or password fields.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-5817

- **Reference:** CVE-2003-0377
  SQL injection in security product, using a crafted group name.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2003-0377

- **Reference:** CVE-2008-2380
  SQL injection in authentication library.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-2380

- **Reference:** CVE-2017-11508
  SQL injection in vulnerability management and reporting tool, using a crafted password.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2017-11508

## Weakness Ordinalities

- Primary
- Resultant

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1005|7PK - Input Validation and Representation]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1027|OWASP Top Ten 2017 Category A1 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1131|CISQ Quality Measures (2016) - Security]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1308|CISQ Quality Measures - Security]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-137|Data Neutralization Issues]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1409|Comprehensive Categorization: Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-713|OWASP Top Ten 2007 Category A2 - Injection Flaws]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-722|OWASP Top Ten 2004 Category A1 - Unvalidated Input]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-727|OWASP Top Ten 2004 Category A6 - Injection Flaws]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-751|2009 Top 25 - Insecure Interaction Between Components]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-801|2010 Top 25 - Insecure Interaction Between Components]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-810|OWASP Top Ten 2010 Category A1 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-864|2011 Top 25 - Insecure Interaction Between Components]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-929|OWASP Top Ten 2013 Category A1 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-990|SFP Secondary Cluster: Tainted Input to Command]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1200|Weaknesses in the 2019 CWE Top 25 Most Dangerous Software Errors]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1337|Weaknesses in the 2021 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1340|CISQ Data Protection Measures]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1350|Weaknesses in the 2020 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1387|Weaknesses in the 2022 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1425|Weaknesses in the 2023 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1430|Weaknesses in the 2024 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1435|Weaknesses in the 2025 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-635|Weaknesses Originally Used by NVD from 2008 to 2016]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-884|CWE Cross-section]]

## Vulnerability Mapping Notes

**Usage:** Allowed

**Reason:** Acceptable-Use

**Rationale:** This CWE entry is at the Base level of abstraction, which is a preferred level of abstraction for mapping to the root causes of vulnerabilities.

**Comments:** Carefully read both the name and description to ensure that this mapping is an appropriate fit. Do not try to 'force' a mapping to a lower-level Base/Variant simply to comply with this preferred level of abstraction.

## Related Attack Patterns

- CAPEC-108
- CAPEC-109
- CAPEC-110
- CAPEC-470
- CAPEC-66
- CAPEC-7

## References

- [[REF-1460|NT Web Technology Vulnerabilities]] — by rain.forest.puppy — https://phrack.org/issues/54/8 — (URL validated: 2025-07-24)
- [[REF-44|24 Deadly Sins of Software Security]] — by Michael Howard, David LeBlanc, John Viega
- [[REF-7|Writing Secure Code]] — by Michael Howard, David LeBlanc — https://www.microsoftpressstore.com/store/writing-secure-code-9780735617223
- [[REF-867|SQL Injection Prevention Cheat Sheet]] — by OWASP — https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html — (URL validated: 2025-08-04)
- [[REF-868|SQL Injection Attacks by Example]] — by Steven Friedl — http://www.unixwiz.net/techtips/sql-injection.html
- [[REF-869|SQL Injection Cheat Sheet]] — by Ferruh Mavituna — https://web.archive.org/web/20080126180244/http://ferruh.mavituna.com/sql-injection-cheatsheet-oku/ — (URL validated: 2023-04-07)
- [[REF-870|The Database Hacker's Handbook: Defending Database Servers]] — by David Litchfield, Chris Anley, John Heasman, Bill Grindlay
- [[REF-871|The Oracle Hacker's Handbook: Hacking and Defending Oracle]] — by David Litchfield
- [[REF-872|SQL Injection]] — by Microsoft — https://learn.microsoft.com/en-us/previous-versions/sql/sql-server-2008-r2/ms161953(v=sql.105)?redirectedfrom=MSDN — (URL validated: 2023-04-07)
- [[REF-873|SQL Injection Attack]] — by Microsoft Security Vulnerability Research & Defense — https://msrc.microsoft.com/blog/2008/05/sql-injection-attack/ — (URL validated: 2023-04-07)
- [[REF-874|Giving SQL Injection the Respect it Deserves]] — by Michael Howard — https://learn.microsoft.com/en-us/archive/blogs/michael_howard/giving-sql-injection-the-respect-it-deserves — (URL validated: 2023-04-07)
- [[REF-875|Top 25 Series - Rank 2 - SQL Injection]] — by Frank Kim — https://www.sans.org/blog/top-25-series-rank-2-sql-injection/ — (URL validated: 2023-04-07)
- [[REF-76|Least Privilege]] — by Sean Barnum, Michael Gegick — https://web.archive.org/web/20211209014121/https://www.cisa.gov/uscert/bsi/articles/knowledge/principles/least-privilege — (URL validated: 2023-04-07)
- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh
- [[REF-62|The Art of Software Security Assessment]] — by Mark Dowd, John McDonald, Justin Schuh
- [[REF-962|Automated Source Code Security Measure (ASCSM)]] — by Object Management Group (OMG) — http://www.omg.org/spec/ASCSM/1.0/
- [[REF-1447|Secure by Design Alert: Eliminating SQL Injection Vulnerabilities in Software]] — by Cybersecurity and Infrastructure Security Agency — https://www.cisa.gov/resources-tools/resources/secure-design-alert-eliminating-sql-injection-vulnerabilities-software — (URL validated: 2024-07-14)
- [[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]] — by Gregory Larsen, E. Kenneth Hong Fong, David A. Wheeler, Rama S. Moorthy — https://www.ida.org/-/media/feature/publications/s/st/stateoftheart-resources-soar-for-software-vulnerability-detection-test-and-evaluation/p-5061.ashx — (URL validated: 2025-09-05)
- [[REF-1481|D3FEND: Application Layer Firewall]] — by D3FEND — https://d3fend.mitre.org/dao/artifact/d3f:ApplicationLayerFirewall/ — (URL validated: 2025-09-06)
- [[REF-1482|D3FEND: D3-TL Trusted Library]] — by D3FEND — https://d3fend.mitre.org/technique/d3f:TrustedLibrary/ — (URL validated: 2025-09-06)

## Notes

- **Relationship:** SQL injection can be resultant from special character mismanagement, MAID, or denylist/allowlist problems. It can be primary to authentication errors.

## Content History

### Submissions

- 2006-07-19 — PLOVER (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital (1.0, 2008-09-09): updated Time_of_Introduction
- 2008-08-01 — KDM Analytics (1.0, 2008-09-09): added/updated white box definitions
- 2008-08-15 — Veracode (1.0, 2008-09-09): Suggested OWASP Top Ten 2004 mapping
- 2008-09-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Common_Consequences, Modes_of_Introduction, Name, Relationships, Other_Notes, Relationship_Notes, Taxonomy_Mappings
- 2008-10-14 — CWE Content Team — MITRE: updated Description
- 2008-11-24 — CWE Content Team — MITRE: updated Observed_Examples
- 2009-01-12 — CWE Content Team — MITRE: updated Demonstrative_Examples, Description, Enabling_Factors_for_Exploitation, Modes_of_Introduction, Name, Observed_Examples, Other_Notes, Potential_Mitigations, References, Relationships
- 2009-03-10 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2009-05-27 — CWE Content Team — MITRE: updated Demonstrative_Examples, Name, Related_Attack_Patterns
- 2009-07-17 — KDM Analytics: Improved the White_Box_Definition
- 2009-07-27 — CWE Content Team — MITRE: updated Description, Name, White_Box_Definitions
- 2009-12-28 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2010-02-16 — CWE Content Team — MITRE: updated Demonstrative_Examples, Detection_Factors, Potential_Mitigations, References, Relationships, Taxonomy_Mappings
- 2010-04-05 — CWE Content Team — MITRE: updated Demonstrative_Examples, Potential_Mitigations
- 2010-06-21 — CWE Content Team — MITRE: updated Common_Consequences, Demonstrative_Examples, Description, Detection_Factors, Name, Potential_Mitigations, References, Relationships
- 2010-09-27 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2011-03-29 — CWE Content Team — MITRE: updated Demonstrative_Examples
- 2011-06-01 — CWE Content Team — MITRE: updated Common_Consequences
- 2011-06-27 — CWE Content Team — MITRE: updated Relationships
- 2011-09-13 — CWE Content Team — MITRE: updated Potential_Mitigations, References
- 2012-05-11 — CWE Content Team — MITRE: updated Potential_Mitigations, References, Related_Attack_Patterns, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-07-17 — CWE Content Team — MITRE: updated Relationships
- 2014-06-23 — CWE Content Team — MITRE: updated Relationships
- 2014-07-30 — CWE Content Team — MITRE: updated Detection_Factors, Relationships, Taxonomy_Mappings
- 2015-12-07 — CWE Content Team — MITRE: updated Relationships
- 2017-05-03 — CWE Content Team — MITRE: updated Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Applicable_Platforms, Demonstrative_Examples, Enabling_Factors_for_Exploitation, Likelihood_of_Exploit, Modes_of_Introduction, Observed_Examples, References, Relationships, White_Box_Definitions
- 2018-03-27 — CWE Content Team — MITRE: updated References, Relationships
- 2019-01-03 — CWE Content Team — MITRE: updated References, Relationships, Taxonomy_Mappings
- 2019-06-20 — CWE Content Team — MITRE: updated Relationships
- 2019-09-19 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships, Time_of_Introduction
- 2020-06-25 — CWE Content Team — MITRE: updated Demonstrative_Examples, Potential_Mitigations, Relationship_Notes
- 2020-08-20 — CWE Content Team — MITRE: updated Relationships
- 2020-12-10 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2021-07-20 — CWE Content Team — MITRE: updated Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2022-06-28 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2022-10-13 — CWE Content Team — MITRE: updated Observed_Examples, References
- 2023-01-31 — CWE Content Team — MITRE: updated Demonstrative_Examples, Description
- 2023-04-27 — CWE Content Team — MITRE: updated References, Relationships, Time_of_Introduction
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes, Relationships
- 2024-02-29 — CWE Content Team — MITRE (4.14, 2024-02-29): updated Demonstrative_Examples, Observed_Examples
- 2024-07-16 — CWE Content Team — MITRE (4.15, 2024-07-16): updated Alternate_Terms, Common_Consequences, Description, Diagram, References
- 2024-11-19 — CWE Content Team — MITRE (4.16, 2024-11-19): updated Relationships
- 2025-04-03 — CWE Content Team — MITRE (4.17, 2025-04-03): updated Applicable_Platforms, Demonstrative_Examples, References
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Detection_Factors, Potential_Mitigations, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Observed_Examples, Relationships, Weakness_Ordinalities
