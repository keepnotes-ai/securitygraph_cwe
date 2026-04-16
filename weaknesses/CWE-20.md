---
_id: "CWE-20"
title: "Improper Input Validation"
related:
  - "[[CWE-707|Improper Neutralization]]"
  - "[[CWE-345|Insufficient Verification of Data Authenticity]]"
  - "[[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]"
  - "[[CWE-41|Improper Resolution of Path Equivalence]]"
  - "[[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]"
  - "[[CWE-119|Improper Restriction of Operations within the Bounds of a Memory Buffer]]"
  - "[[CWE-770|Allocation of Resources Without Limits or Throttling]]"
abstraction: "Class"
structure: "Simple"
status: "Stable"
diagram: "/data/images/CWE-20-Diagram.png"
likelihood_of_exploit: "High"
taxonomy_mappings:
  -
    taxonomy_name: "7 Pernicious Kingdoms"
    entry_name: "Input validation and representation"
  -
    taxonomy_name: "OWASP Top Ten 2004"
    entry_id: "A1"
    entry_name: "Unvalidated Input"
    mapping_fit: "CWE More Specific"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "ERR07-C"
    entry_name: "Prefer functions that support error checking over equivalent functions that don't"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "FIO30-C"
    entry_name: "Exclude user input from format strings"
    mapping_fit: "CWE More Abstract"
  -
    taxonomy_name: "CERT C Secure Coding"
    entry_id: "MEM10-C"
    entry_name: "Define and use a pointer validation function"
  -
    taxonomy_name: "WASC"
    entry_id: "20"
    entry_name: "Improper Input Handling"
  -
    taxonomy_name: "Software Fault Patterns"
    entry_id: "SFP25"
    entry_name: "Tainted input to variable"
related_attack_patterns:
  -
    capec_id: "10"
  -
    capec_id: "101"
  -
    capec_id: "104"
  -
    capec_id: "108"
  -
    capec_id: "109"
  -
    capec_id: "110"
  -
    capec_id: "120"
  -
    capec_id: "13"
  -
    capec_id: "135"
  -
    capec_id: "136"
  -
    capec_id: "14"
  -
    capec_id: "153"
  -
    capec_id: "182"
  -
    capec_id: "209"
  -
    capec_id: "22"
  -
    capec_id: "23"
  -
    capec_id: "230"
  -
    capec_id: "231"
  -
    capec_id: "24"
  -
    capec_id: "250"
  -
    capec_id: "261"
  -
    capec_id: "267"
  -
    capec_id: "28"
  -
    capec_id: "3"
  -
    capec_id: "31"
  -
    capec_id: "42"
  -
    capec_id: "43"
  -
    capec_id: "45"
  -
    capec_id: "46"
  -
    capec_id: "47"
  -
    capec_id: "473"
  -
    capec_id: "52"
  -
    capec_id: "53"
  -
    capec_id: "588"
  -
    capec_id: "63"
  -
    capec_id: "64"
  -
    capec_id: "664"
  -
    capec_id: "67"
  -
    capec_id: "7"
  -
    capec_id: "71"
  -
    capec_id: "72"
  -
    capec_id: "73"
  -
    capec_id: "78"
  -
    capec_id: "79"
  -
    capec_id: "8"
  -
    capec_id: "80"
  -
    capec_id: "81"
  -
    capec_id: "83"
  -
    capec_id: "85"
  -
    capec_id: "88"
  -
    capec_id: "9"
references:
  - "[[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]]"
  - "[[REF-166|Input Validation with ESAPI - Very Important]]"
  - "[[REF-45|OWASP Enterprise Security API (ESAPI) Project]]"
  - "[[REF-168|Hacking Exposed Web Applications, Second Edition]]"
  - "[[REF-48|Input validation or output filtering, which is better?]]"
  - "[[REF-170|The importance of input validation]]"
  - "[[REF-7|Writing Secure Code]]"
  - "[[REF-1109|LANGSEC: Language-theoretic Security]]"
  - "[[REF-1110|LangSec: Recognition, Validation, and Compositional Correctness for Real World Security]]"
  - "[[REF-1111|Curing the Vulnerable Parser: Design Patterns for Secure Input Handling]]"
  - "[[REF-1287|Supplemental Details - 2022 CWE Top 25]]"
  - "[[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]]"
---

## Description

The product receives input or data, but it does
        not validate or incorrectly validates that the input has the
        properties that are required to process the data safely and
        correctly.

## Extended Description

Input validation is a frequently-used technique
	   for checking potentially dangerous inputs in order to
	   ensure that the inputs are safe for processing within the
	   code, or when communicating with other components.

Input can consist of:

- raw data - strings, numbers, parameters, file contents, etc.
- metadata - information about the raw data, such as headers or size

Data can be simple or structured.  Structured data
	   can be composed of many nested layers, composed of
	   combinations of metadata and raw data, with other simple or
	   structured data.

Many properties of raw data or metadata may need
	   to be validated upon entry into the code, such
	   as:

- specified quantities such as size, length, frequency, price, rate, number of operations, time, etc.
- implied or derived quantities, such as the actual size of a file instead of a specified size
- indexes, offsets, or positions into more complex data structures
- symbolic keys or other elements into hash tables, associative arrays, etc.
- well-formedness, i.e. syntactic correctness - compliance with expected syntax
- lexical token correctness - compliance with rules for what is treated as a token
- specified or derived type - the actual type of the input (or what the input appears to be)
- consistency - between individual data elements, between raw data and metadata, between references, etc.
- conformance to domain-specific rules, e.g. business logic
- equivalence - ensuring that equivalent inputs are treated the same
- authenticity, ownership, or other attestations about the input, e.g. a cryptographic signature to prove the source of the data

Implied or derived properties of data must often
	   be calculated or inferred by the code itself.  Errors in
	   deriving properties may be considered a contributing factor
	   to improper input validation.

## Common Consequences

- **Impact:** DoS: Crash, Exit, or Restart, DoS: Resource Consumption (CPU), DoS: Resource Consumption (Memory)
  **Scope:** Availability
  An attacker could provide unexpected values and cause a program crash or arbitrary control of resource allocation, leading to excessive consumption of resources such as memory and CPU.

- **Impact:** Read Memory, Read Files or Directories
  **Scope:** Confidentiality
  An attacker could read confidential data if they are able to control resource references.

- **Impact:** Modify Memory, Execute Unauthorized Code or Commands
  **Scope:** Integrity, Confidentiality, Availability
  An attacker could use malicious input to modify data or possibly alter control flow in unexpected ways, including arbitrary command execution.

## Detection Methods

- **Method:** Automated Static Analysis
  Some instances of improper input validation can be detected using automated static analysis.

  A static analysis tool might allow the user to specify which application-specific methods or functions perform input validation; the tool might also have built-in knowledge of validation frameworks such as Struts. The tool may then suppress or de-prioritize any associated warnings. This allows the analyst to focus on areas of the software in which input validation does not appear to be present.

  Except in the cases described in the previous paragraph, automated static analysis might not be able to recognize when proper input validation is being performed, leading to false positives - i.e., warnings that do not have any security consequences or require any code changes.

- **Method:** Manual Static Analysis
  When custom input validation is required, such as when enforcing business rules, manual analysis is necessary to ensure that the validation is properly implemented.

- **Method:** Fuzzing
  Fuzzing techniques can be useful for detecting input validation errors. When unexpected inputs are provided to the software, the software should not crash or otherwise become unstable, and it should generate application-controlled error messages. If exceptions or interpreter-generated error messages occur, this indicates that the input was not detected and handled within the application logic itself.

- **Method:** Automated Static Analysis - Binary or Bytecode
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Bytecode Weakness Analysis - including disassembler + source code weakness analysis
  - Binary Weakness Analysis - including disassembler + source code weakness analysis
  **Effectiveness:** SOAR Partial

- **Method:** Manual Static Analysis - Binary or Bytecode
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Cost effective for partial coverage:

  - Binary / Bytecode disassembler - then use manual analysis for vulnerabilities & anomalies
  **Effectiveness:** SOAR Partial

- **Method:** Dynamic Analysis with Automated Results Interpretation
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Web Application Scanner
  - Web Services Scanner
  - Database Scanners
  **Effectiveness:** High

- **Method:** Dynamic Analysis with Manual Results Interpretation
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Fuzz Tester
  - Framework-based Fuzzer

  Cost effective for partial coverage:

  - Host Application Interface Scanner
  - Monitored Virtual Environment - run potentially malicious code in sandbox / wrapper / virtual machine, see if it does anything suspicious
  **Effectiveness:** High

- **Method:** Manual Static Analysis - Source Code
  According to SOAR [REF-1479], the following detection techniques may be useful:

  Highly cost effective:

  - Focused Manual Spotcheck - Focused manual analysis of source
  - Manual Source Code Review (not inspections)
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

  - Inspection (IEEE 1028 standard) (can apply to requirements, design, source code, etc.)
  - Formal Methods / Correct-By-Construction

  Cost effective for partial coverage:

  - Attack Modeling
  **Effectiveness:** High

## Potential Mitigations

- **Phase:** Architecture and Design
  Consider using language-theoretic security (LangSec) techniques that characterize inputs using a formal language and build "recognizers" for that language.  This effectively requires parsing to be a distinct layer that effectively enforces a boundary between raw input and internal data representations, instead of allowing parser code to be scattered throughout the program, where it could be subject to errors or inconsistencies that create weaknesses. [REF-1109] [REF-1110] [REF-1111]

- **Phase:** Architecture and Design
  Use an input validation framework such as Struts or the OWASP ESAPI Validation API. Note that using a framework does not automatically address all input validation problems; be mindful of weaknesses that could arise from misusing the framework itself (CWE-1173).

- **Phase:** Architecture and Design, Implementation
  Understand all the potential areas where untrusted inputs can enter the product, including but not limited to: parameters or arguments, cookies, anything read from the network, environment variables, reverse DNS lookups, query results, request headers, URL components, e-mail, files, filenames, databases, and any external systems that provide data to the application. Remember that such inputs may be obtained indirectly through API calls.

- **Phase:** Implementation
  Assume all input is malicious. Use an "accept known good" input validation strategy, i.e., use a list of acceptable inputs that strictly conform to specifications. Reject any input that does not strictly conform to specifications, or transform it into something that does.

  When performing input validation, consider all potentially relevant properties, including length, type of input, the full range of acceptable values, missing or extra inputs, syntax, consistency across related fields, and conformance to business rules. As an example of business rule logic, "boat" may be syntactically valid because it only contains alphanumeric characters, but it is not valid if the input is only expected to contain colors such as "red" or "blue."

  Do not rely exclusively on looking for malicious or malformed inputs.  This is likely to miss at least one undesirable input, especially if the code's environment changes. This can give attackers enough room to bypass the intended validation. However, denylists can be useful for detecting potential attacks or determining which inputs are so malformed that they should be rejected outright.
  **Effectiveness:** High

- **Phase:** Architecture and Design
  For any security checks that are performed on the client side, ensure that these checks are duplicated on the server side, in order to avoid CWE-602. Attackers can bypass the client-side checks by modifying values after the checks have been performed, or by changing the client to remove the client-side checks entirely. Then, these modified values would be submitted to the server.

  Even though client-side checks provide minimal benefits with respect to server-side security, they are still useful. First, they can support intrusion detection. If the server receives input that should have been rejected by the client, then it may be an indication of an attack. Second, client-side error-checking can provide helpful feedback to the user about the expectations for valid input. Third, there may be a reduction in server-side processing time for accidental input errors, although this is typically a small savings.

- **Phase:** Implementation
  When your application combines data from multiple sources, perform the validation after the sources have been combined. The individual data elements may pass the validation step but violate the intended restrictions after they have been combined.

- **Phase:** Implementation
  Be especially careful to validate all input when invoking code that crosses language boundaries, such as from an interpreted language to native code. This could create an unexpected interaction between the language boundaries. Ensure that you are not violating any of the expectations of the language with which you are interfacing. For example, even though Java may not be susceptible to buffer overflows, providing a large argument in a call to native code might trigger an overflow.

- **Phase:** Implementation
  Directly convert your input type into the expected data type, such as using a conversion function that translates a string into a number. After converting to the expected data type, ensure that the input's values fall within the expected range of allowable values and that multi-field consistencies are maintained.

- **Phase:** Implementation
  Inputs should be decoded and canonicalized to the application's current internal representation before being validated (CWE-180, CWE-181). Make sure that your application does not inadvertently decode the same input twice (CWE-174). Such errors could be used to bypass allowlist schemes by introducing dangerous inputs after they have been checked. Use libraries such as the OWASP ESAPI Canonicalization control.

  Consider performing repeated canonicalization until your input does not change any more. This will avoid double-decoding and similar scenarios, but it might inadvertently modify inputs that are allowed to contain properly-encoded dangerous content.

- **Phase:** Implementation
  When exchanging data between components, ensure that both components are using the same character encoding. Ensure that the proper encoding is applied at each interface. Explicitly set the encoding you are using whenever the protocol allows you to do so.

## Relationships

- **Nature:** ChildOf
  **Target:** [[CWE-707|Improper Neutralization]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** PeerOf
  **Target:** [[CWE-345|Insufficient Verification of Data Authenticity]]
  **View:** [[CWE-1000|Research Concepts]]
  **Ordinal:** Primary

- **Nature:** CanPrecede
  **Target:** [[CWE-22|Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** CanPrecede
  **Target:** [[CWE-41|Improper Resolution of Path Equivalence]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** CanPrecede
  **Target:** [[CWE-74|Improper Neutralization of Special Elements in Output Used by a Downstream Component ('Injection')]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** CanPrecede
  **Target:** [[CWE-119|Improper Restriction of Operations within the Bounds of a Memory Buffer]]
  **View:** [[CWE-1000|Research Concepts]]

- **Nature:** CanPrecede
  **Target:** [[CWE-770|Allocation of Resources Without Limits or Throttling]]
  **View:** [[CWE-1000|Research Concepts]]

## Modes Of Introduction

- **Phase:** Architecture and Design

- **Phase:** Implementation
  REALIZATION: This weakness is caused during implementation of an architectural security tactic.

  If a programmer believes that an attacker cannot modify certain inputs, then the programmer might not perform any input validation at all. For example, in web applications, many programmers believe that cookies and hidden form fields can not be modified from a web browser (CWE-472), although they can be altered using a proxy or a custom program. In a client-server architecture, the programmer might assume that client-side security checks cannot be bypassed, even when a custom client could be written that skips those checks (CWE-602).

## Applicable Platforms

### Languages

- Class: Not Language-Specific Often prevalence

## Demonstrative Examples

### Example 1

This example demonstrates a shopping interaction in which the user is free to specify the quantity of items to be purchased and a total is calculated.

**Example Code (Bad, Java):**

```text
...
public static final double price = 20.00;
int quantity = currentUser.getAttribute("quantity");
double total = price * quantity;
chargeUser(total);
...
```

The user has no control over the price variable, however the code does not prevent a negative value from being specified for quantity. If an attacker were to provide a negative value, then the user would have their account credited instead of debited.

### Example 2

This example asks the user for a height and width of an m X n game board with a maximum dimension of 100 squares.

**Example Code (Bad, C):**

```text
...
#define MAX_DIM 100
...
*/* board dimensions */*

int m,n, error;
board_square_t *board;
printf("Please specify the board height: \n");
error = scanf("%d", &m);
if ( EOF == error ){die("No integer passed: Die evil hacker!\n");

}
printf("Please specify the board width: \n");
error = scanf("%d", &n);
if ( EOF == error ){die("No integer passed: Die evil hacker!\n");

}
if ( m > MAX_DIM || n > MAX_DIM ) {die("Value too large: Die evil hacker!\n");

}
board = (board_square_t*) malloc( m * n * sizeof(board_square_t));
...
```

While this code checks to make sure the user cannot specify large, positive integers and consume too much memory, it does not check for negative values supplied by the user. As a result, an attacker can perform a resource consumption (CWE-400) attack against this program by specifying two, large negative values that will not overflow, resulting in a very large memory allocation (CWE-789) and possibly a system crash. Alternatively, an attacker can provide very large negative values which will cause an integer overflow (CWE-190) and unexpected behavior will follow depending on how the values are treated in the remainder of the program.

### Example 3

The following example shows a PHP application in which the programmer attempts to display a user's birthday and homepage.

**Example Code (Bad, PHP):**

```text
$birthday = $_GET['birthday'];
$homepage = $_GET['homepage'];
echo "Birthday: $birthday<br>Homepage: <a href=$homepage>click here</a>"
```

**Example Code (Attack):**

```text
2009-01-09--
```

The programmer intended for $birthday to be in a date format and $homepage to be a valid URL. However, since the values are derived from an HTTP request, if an attacker can trick a victim into clicking a crafted URL with <script> tags providing the values for birthday and / or homepage, then the script will run on the client's browser when the web server echoes the content. Notice that even if the programmer were to defend the $birthday variable by restricting input to integers and dashes, it would still be possible for an attacker to provide a string of the form:

If this data were used in a SQL statement, it would treat the remainder of the statement as a comment. The comment could disable other security-related logic in the statement. In this case, encoding combined with input validation would be a more useful protection mechanism.

Furthermore, an XSS (CWE-79) attack or SQL injection (CWE-89) are just a few of the potential consequences when input validation is not used. Depending on the context of the code, CRLF Injection (CWE-93), Argument Injection (CWE-88), or Command Injection (CWE-77) may also be possible.

### Example 4

The following example takes a user-supplied value to allocate an array of objects and then operates on the array.

**Example Code (Bad, Java):**

```text
private void buildList ( int untrustedListSize ){if ( 0 > untrustedListSize ){die("Negative value supplied for list size, die evil hacker!");

}
Widget[] list = new Widget [ untrustedListSize ];
list[0] = new Widget();

}
```

This example attempts to build a list from a user-specified value, and even checks to ensure a non-negative value is supplied. If, however, a 0 value is provided, the code will build an array of size 0 and then try to store a new Widget in the first location, causing an exception to be thrown.

### Example 5

This Android application has registered to handle a URL when sent an intent:

**Example Code (Bad, Java):**

```text
*...*
IntentFilter filter = new IntentFilter("com.example.URLHandler.openURL");
MyReceiver receiver = new MyReceiver();
registerReceiver(receiver, filter);
*...*

public class UrlHandlerReceiver extends BroadcastReceiver {@Override
public void onReceive(Context context, Intent intent) {if("com.example.URLHandler.openURL".equals(intent.getAction())) {String URL = intent.getStringExtra("URLToOpen");
int length = URL.length();

*...*
}

}

}
```

The application assumes the URL will always be included in the intent. When the URL is not present, the call to getStringExtra() will return null, thus causing a null pointer exception when length() is called.

## Observed Examples

- **Reference:** CVE-2024-37032
  Large language model (LLM) management tool does not
                 validate the format of a digest value (CWE-1287) from a
                 private, untrusted model registry, enabling relative
                 path traversal (CWE-23), a.k.a. Probllama
  **Link:** https://www.cve.org/CVERecord?id=CVE-2024-37032

- **Reference:** CVE-2022-45918
  Chain: a learning management tool debugger uses external input to locate previous session logs (CWE-73) and does not properly validate the given path (CWE-20), allowing for filesystem path traversal using "../" sequences (CWE-24)
  **Link:** https://www.cve.org/CVERecord?id=CVE-2022-45918

- **Reference:** CVE-2021-30860
  Chain: improper input validation (CWE-20) leads to integer overflow (CWE-190) in mobile OS, as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-30860

- **Reference:** CVE-2021-30663
  Chain: improper input validation (CWE-20) leads to integer overflow (CWE-190) in mobile OS, as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-30663

- **Reference:** CVE-2021-22205
  Chain: backslash followed by a newline can bypass a validation step (CWE-20), leading to eval injection (CWE-95), as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-22205

- **Reference:** CVE-2021-21220
  Chain: insufficient input validation (CWE-20) in browser allows heap corruption (CWE-787), as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-21220

- **Reference:** CVE-2020-9054
  Chain: improper input validation (CWE-20) in username parameter, leading to OS command injection (CWE-78), as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-9054

- **Reference:** CVE-2020-3452
  Chain: security product has improper input validation (CWE-20) leading to directory traversal (CWE-22), as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-3452

- **Reference:** CVE-2020-3161
  Improper input validation of HTTP requests in IP phone, as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-3161

- **Reference:** CVE-2020-3580
  Chain: improper input validation (CWE-20) in firewall product leads to XSS (CWE-79), as exploited in the wild per CISA KEV.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2020-3580

- **Reference:** CVE-2021-37147
  Chain: caching proxy server has improper input validation (CWE-20) of headers, allowing HTTP response smuggling (CWE-444) using an "LF line ending"
  **Link:** https://www.cve.org/CVERecord?id=CVE-2021-37147

- **Reference:** CVE-2008-5305
  Eval injection in Perl program using an ID that should only contain hyphens and numbers.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-5305

- **Reference:** CVE-2008-2223
  SQL injection through an ID that was supposed to be numeric.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-2223

- **Reference:** CVE-2008-3477
  lack of input validation in spreadsheet program leads to buffer overflows, integer overflows, array index errors, and memory corruption.
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3477

- **Reference:** CVE-2008-3843
  insufficient validation enables XSS
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3843

- **Reference:** CVE-2008-3174
  driver in security product allows code execution due to insufficient validation
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3174

- **Reference:** CVE-2007-3409
  infinite loop from DNS packet with a label that points to itself
  **Link:** https://www.cve.org/CVERecord?id=CVE-2007-3409

- **Reference:** CVE-2006-6870
  infinite loop from DNS packet with a label that points to itself
  **Link:** https://www.cve.org/CVERecord?id=CVE-2006-6870

- **Reference:** CVE-2008-1303
  missing parameter leads to crash
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-1303

- **Reference:** CVE-2007-5893
  HTTP request with missing protocol version number leads to crash
  **Link:** https://www.cve.org/CVERecord?id=CVE-2007-5893

- **Reference:** CVE-2006-6658
  request with missing parameters leads to information exposure
  **Link:** https://www.cve.org/CVERecord?id=CVE-2006-6658

- **Reference:** CVE-2008-4114
  system crash with offset value that is inconsistent with packet size
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-4114

- **Reference:** CVE-2006-3790
  size field that is inconsistent with packet size leads to buffer over-read
  **Link:** https://www.cve.org/CVERecord?id=CVE-2006-3790

- **Reference:** CVE-2008-2309
  product uses a denylist to identify potentially dangerous content, allowing attacker to bypass a warning
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-2309

- **Reference:** CVE-2008-3494
  security bypass via an extra header
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3494

- **Reference:** CVE-2008-3571
  empty packet triggers reboot
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3571

- **Reference:** CVE-2006-5525
  incomplete denylist allows SQL injection
  **Link:** https://www.cve.org/CVERecord?id=CVE-2006-5525

- **Reference:** CVE-2008-1284
  NUL byte in theme name causes directory traversal impact to be worse
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-1284

- **Reference:** CVE-2008-0600
  kernel does not validate an incoming pointer before dereferencing it
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-0600

- **Reference:** CVE-2008-1738
  anti-virus product has insufficient input validation of hooked SSDT functions, allowing code execution
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-1738

- **Reference:** CVE-2008-1737
  anti-virus product allows DoS via zero-length field
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-1737

- **Reference:** CVE-2008-3464
  driver does not validate input from userland to the kernel
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3464

- **Reference:** CVE-2008-2252
  kernel does not validate parameters sent in from userland, allowing code execution
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-2252

- **Reference:** CVE-2008-2374
  lack of validation of string length fields allows memory consumption or buffer over-read
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-2374

- **Reference:** CVE-2008-1440
  lack of validation of length field leads to infinite loop
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-1440

- **Reference:** CVE-2008-1625
  lack of validation of input to an IOCTL allows code execution
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-1625

- **Reference:** CVE-2008-3177
  zero-length attachment causes crash
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3177

- **Reference:** CVE-2007-2442
  zero-length input causes free of uninitialized pointer
  **Link:** https://www.cve.org/CVERecord?id=CVE-2007-2442

- **Reference:** CVE-2008-5563
  crash via a malformed frame structure
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-5563

- **Reference:** CVE-2008-5285
  infinite loop from a long SMTP request
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-5285

- **Reference:** CVE-2008-3812
  router crashes with a malformed packet
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3812

- **Reference:** CVE-2008-3680
  packet with invalid version number leads to NULL pointer dereference
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3680

- **Reference:** CVE-2008-3660
  crash via multiple "." characters in file extension
  **Link:** https://www.cve.org/CVERecord?id=CVE-2008-3660

## Weakness Ordinalities

- Primary

## Memberships

- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1005|7PK - Input Validation and Representation]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1019|Validate Inputs]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1163|SEI CERT C Coding Standard - Guidelines 09. Input Output (FIO)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1347|OWASP Top Ten 2021 Category A03:2021 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1382|ICS Operations (& Maintenance): Emerging Energy Technologies]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1406|Comprehensive Categorization: Improper Input Validation]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-1440|OWASP Top Ten 2025 Category A05:2025 - Injection]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-722|OWASP Top Ten 2004 Category A1 - Unvalidated Input]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-738|CERT C Secure Coding Standard (2008) Chapter 5 - Integers (INT)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-742|CERT C Secure Coding Standard (2008) Chapter 9 - Memory Management (MEM)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-746|CERT C Secure Coding Standard (2008) Chapter 13 - Error Handling (ERR)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-747|CERT C Secure Coding Standard (2008) Chapter 14 - Miscellaneous (MSC)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-751|2009 Top 25 - Insecure Interaction Between Components]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-872|CERT C++ Secure Coding Section 04 - Integers (INT)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-876|CERT C++ Secure Coding Section 08 - Memory Management (MEM)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-883|CERT C++ Secure Coding Section 49 - Miscellaneous (MSC)]]
- **Nature:** MemberOf **Type:** Category **Target:** [[CWE-994|SFP Secondary Cluster: Tainted Input to Variable]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1003|Weaknesses for Simplified Mapping of Published Vulnerabilities]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1200|Weaknesses in the 2019 CWE Top 25 Most Dangerous Software Errors]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1337|Weaknesses in the 2021 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1350|Weaknesses in the 2020 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1387|Weaknesses in the 2022 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1425|Weaknesses in the 2023 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1430|Weaknesses in the 2024 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-1435|Weaknesses in the 2025 CWE Top 25 Most Dangerous Software Weaknesses]]
- **Nature:** MemberOf **Type:** View **Target:** [[CWE-635|Weaknesses Originally Used by NVD from 2008 to 2016]]

## Vulnerability Mapping Notes

**Usage:** Discouraged

**Reason:** Frequent Misuse, Frequent Misinterpretation, Abstraction

**Rationale:** CWE-20 is commonly misused in low-information vulnerability reports when lower-level CWEs could be used instead, or when more details about the vulnerability are available [REF-1287]. It is not useful for trend analysis. It is also a level-1 Class (i.e., a child of a Pillar). Finally, it is often used when the root cause issue is related to how input is incorrectly transformed, instead of "validated" to be correct as-is.

**Comments:** Within CWE, the "input validation" term focuses on the act of checking whether an input is already safe, which is different from other techniques that ensure safe processing of input.  Carefully perform root-cause analysis to be sure that the issue is not due to techniques that attempt to transform potentially-dangerous input into something safe, such as filtering (CWE-790) - which attempts to remove dangerous inputs - or encoding/escaping (CWE-116), which attempts to ensure that the input is not misinterpreted when it is included in output to another component. If the issue is truly due to imroper input validation, consider using lower-level children such as Improper Use of Validation Framework (CWE-1173) or improper validation involving specific types or properties of input such as Specified Quantity (CWE-1284); Specified Index, Position, or Offset (CWE-1285); Syntactic Correctness (CWE-1286); Specified Type (CWE-1287); Consistency within Input (CWE-1288); or Unsafe Equivalence (CWE-1289).

## Related Attack Patterns

- CAPEC-10
- CAPEC-101
- CAPEC-104
- CAPEC-108
- CAPEC-109
- CAPEC-110
- CAPEC-120
- CAPEC-13
- CAPEC-135
- CAPEC-136
- CAPEC-14
- CAPEC-153
- CAPEC-182
- CAPEC-209
- CAPEC-22
- CAPEC-23
- CAPEC-230
- CAPEC-231
- CAPEC-24
- CAPEC-250
- CAPEC-261
- CAPEC-267
- CAPEC-28
- CAPEC-3
- CAPEC-31
- CAPEC-42
- CAPEC-43
- CAPEC-45
- CAPEC-46
- CAPEC-47
- CAPEC-473
- CAPEC-52
- CAPEC-53
- CAPEC-588
- CAPEC-63
- CAPEC-64
- CAPEC-664
- CAPEC-67
- CAPEC-7
- CAPEC-71
- CAPEC-72
- CAPEC-73
- CAPEC-78
- CAPEC-79
- CAPEC-8
- CAPEC-80
- CAPEC-81
- CAPEC-83
- CAPEC-85
- CAPEC-88
- CAPEC-9

## References

- [[REF-6|Seven Pernicious Kingdoms: A Taxonomy of Software Security Errors]] — by Katrina Tsipenyuk, Brian Chess, Gary McGraw — https://samate.nist.gov/SSATTM_Content/papers/Seven%20Pernicious%20Kingdoms%20-%20Taxonomy%20of%20Sw%20Security%20Errors%20-%20Tsipenyuk%20-%20Chess%20-%20McGraw.pdf
- [[REF-166|Input Validation with ESAPI - Very Important]] — by Jim Manico — https://manicode.blogspot.com/2008/08/input-validation-with-esapi.html — (URL validated: 2023-04-07)
- [[REF-45|OWASP Enterprise Security API (ESAPI) Project]] — by OWASP — https://owasp.org/www-project-enterprise-security-api/ — (URL validated: 2025-07-24)
- [[REF-168|Hacking Exposed Web Applications, Second Edition]] — by Joel Scambray, Mike Shema, Caleb Sima
- [[REF-48|Input validation or output filtering, which is better?]] — by Jeremiah Grossman — https://blog.jeremiahgrossman.com/2007/01/input-validation-or-output-filtering.html — (URL validated: 2023-04-07)
- [[REF-170|The importance of input validation]] — by Kevin Beaver — http://searchsoftwarequality.techtarget.com/tip/0,289483,sid92_gci1214373,00.html
- [[REF-7|Writing Secure Code]] — by Michael Howard, David LeBlanc — https://www.microsoftpressstore.com/store/writing-secure-code-9780735617223
- [[REF-1109|LANGSEC: Language-theoretic Security]] — http://langsec.org/
- [[REF-1110|LangSec: Recognition, Validation, and Compositional Correctness for Real World Security]] — http://langsec.org/bof-handout.pdf
- [[REF-1111|Curing the Vulnerable Parser: Design Patterns for Secure Input Handling]] — by Sergey Bratus, Lars Hermerschmidt, Sven M. Hallberg, Michael E. Locasto, Falcon D. Momot, Meredith L. Patterson, Anna Shubina — https://www.usenix.org/system/files/login/articles/login_spring17_08_bratus.pdf
- [[REF-1287|Supplemental Details - 2022 CWE Top 25]] — by MITRE — https://cwe.mitre.org/top25/archive/2022/2022_cwe_top25_supplemental.html#problematicMappingDetails — (URL validated: 2024-11-17)
- [[REF-1479|State-of-the-Art Resources (SOAR) for Software Vulnerability Detection, Test, and Evaluation]] — by Gregory Larsen, E. Kenneth Hong Fong, David A. Wheeler, Rama S. Moorthy — https://www.ida.org/-/media/feature/publications/s/st/stateoftheart-resources-soar-for-software-vulnerability-detection-test-and-evaluation/p-5061.ashx — (URL validated: 2025-09-05)

## Notes

- **Relationship:** CWE-116 and CWE-20 have a close association because, depending on the nature of the structured message, proper input validation can indirectly prevent special characters from changing the meaning of a structured message. For example, by validating that a numeric ID field should only contain the 0-9 characters, the programmer effectively prevents injection attacks.

Multiple techniques exist to transform potentially dangerous input into something safe, which is different than "validation," which is a technique to check if an input is already safe. CWE users need to be cautious during root cause analysis to ensure that an issue is truly an input-validation problem.

- **Maintenance:** As of 2020, this entry is used more often than preferred, and it is a source of frequent confusion. It is being actively modified for CWE 4.1 and subsequent versions.

- **Maintenance:** Concepts such as validation, data transformation, and neutralization are being refined, so relationships between CWE-20 and other entries such as CWE-707 may change in future versions, along with an update to the Vulnerability Theory document.

- **Maintenance:** Input validation - whether missing or incorrect - is such an essential and widespread part of secure development that it is implicit in many different weaknesses. Traditionally, problems such as buffer overflows and XSS have been classified as input validation problems by many security professionals. However, input validation is not necessarily the only protection mechanism available for avoiding such problems, and in some cases it is not even sufficient. The CWE team has begun capturing these subtleties in chains within the Research Concepts view (CWE-1000), but more work is needed.

- **Terminology:** The "input validation" term is extremely common, but it is used in many different ways. In some cases its usage can obscure the real underlying weakness or otherwise hide chaining and composite relationships.

Some people use "input validation" as a general term that covers many different neutralization techniques for ensuring that input is appropriate, such as filtering, i.e., attempting to remove dangerous inputs (related to CWE-790); encoding/escaping, i.e., attempting to ensure that the input is not misinterpreted when it is included in output to another component (related to CWE-116); or canonicalization, which often indirectly removes otherwise-dangerous inputs.  Others use the term in a narrower context to simply mean "checking if an input conforms to expectations without changing it."  CWE uses this narrow interpretation.

Note that "input validation" has very different
	       meanings to different people, or within different
	       classification schemes.  Caution must be used when
	       referencing this CWE entry or mapping to it.  For example,
	       some weaknesses might involve inadvertently giving control
	       to an attacker over an input when they should not be able
	       to provide an input at all, but sometimes this is referred
	       to as input validation.

Finally, it is important to emphasize that the
	   distinctions between input validation and output escaping
	   are often blurred.  Developers must be careful to
	   understand the difference, including how input validation
	   is not always sufficient to prevent vulnerabilities,
	   especially when less stringent data types must be
	   supported, such as free-form text. Consider a SQL injection
	   scenario in which a person's last name is inserted into a
	   query. The name "O'Reilly" would likely pass the validation
	   step since it is a common last name in the English
	   language. However, this valid name cannot be directly
	   inserted into the database because it contains the "'"
	   apostrophe character, which would need to be escaped or
	   otherwise transformed. In this case, removing the
	   apostrophe might reduce the risk of SQL injection, but it
	   would produce incorrect behavior because the wrong name
	   would be recorded.

## Content History

### Submissions

- 2006-07-19 — 7 Pernicious Kingdoms (Draft 3, 2006-07-19)

### Modifications

- 2008-07-01 — Eric Dalci — Cigital: updated Potential_Mitigations, Time_of_Introduction
- 2008-08-15 — Veracode: Suggested OWASP Top Ten 2004 mapping
- 2008-09-08 — CWE Content Team — MITRE: updated Relationships, Other_Notes, Taxonomy_Mappings
- 2008-11-24 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2009-01-12 — CWE Content Team — MITRE: updated Applicable_Platforms, Common_Consequences, Demonstrative_Examples, Description, Likelihood_of_Exploit, Name, Observed_Examples, Other_Notes, Potential_Mitigations, References, Relationship_Notes, Relationships
- 2009-03-10 — CWE Content Team — MITRE: updated Description, Potential_Mitigations
- 2009-05-27 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2009-07-27 — CWE Content Team — MITRE: updated Relationships
- 2009-10-29 — CWE Content Team — MITRE: updated Common_Consequences, Demonstrative_Examples, Maintenance_Notes, Modes_of_Introduction, Observed_Examples, Relationships, Research_Gaps, Terminology_Notes
- 2009-12-28 — CWE Content Team — MITRE: updated Applicable_Platforms, Demonstrative_Examples, Detection_Factors
- 2010-02-16 — CWE Content Team — MITRE: updated Detection_Factors, Potential_Mitigations, References, Taxonomy_Mappings
- 2010-04-05 — CWE Content Team — MITRE: updated Related_Attack_Patterns
- 2010-06-21 — CWE Content Team — MITRE: updated Potential_Mitigations, Research_Gaps, Terminology_Notes
- 2010-09-27 — CWE Content Team — MITRE: updated Potential_Mitigations, Relationships
- 2010-12-13 — CWE Content Team — MITRE: updated Demonstrative_Examples, Description
- 2011-03-29 — CWE Content Team — MITRE: updated Observed_Examples
- 2011-06-01 — CWE Content Team — MITRE: updated Applicable_Platforms, Common_Consequences, Relationship_Notes
- 2011-09-13 — CWE Content Team — MITRE: updated Relationships, Taxonomy_Mappings
- 2012-05-11 — CWE Content Team — MITRE: updated Demonstrative_Examples, References, Related_Attack_Patterns, Relationships
- 2012-10-30 — CWE Content Team — MITRE: updated Potential_Mitigations
- 2013-02-21 — CWE Content Team — MITRE: updated Relationships
- 2013-07-17 — CWE Content Team — MITRE: updated Relationships
- 2014-02-18 — CWE Content Team — MITRE: updated Demonstrative_Examples, Related_Attack_Patterns
- 2014-07-30 — CWE Content Team — MITRE: updated Detection_Factors, Relationships, Taxonomy_Mappings
- 2015-12-07 — CWE Content Team — MITRE: updated Relationships
- 2017-01-19 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Relationships
- 2017-05-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Relationships
- 2017-11-08 — CWE Content Team — MITRE: updated Modes_of_Introduction, References, Relationships, Taxonomy_Mappings
- 2018-03-27 — CWE Content Team — MITRE: updated References
- 2019-01-03 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Relationships
- 2019-06-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Relationships
- 2019-09-19 — CWE Content Team — MITRE: updated Relationships
- 2020-02-24 — CWE Content Team — MITRE: updated Potential_Mitigations, References, Related_Attack_Patterns, Relationships
- 2020-06-25 — CWE Content Team — MITRE: updated Applicable_Platforms, Demonstrative_Examples, Description, Maintenance_Notes, Observed_Examples, Potential_Mitigations, References, Relationship_Notes, Relationships, Research_Gaps, Terminology_Notes
- 2020-08-20 — CWE Content Team — MITRE: updated Potential_Mitigations, Related_Attack_Patterns, Relationships
- 2021-03-15 — CWE Content Team — MITRE: updated Description, Potential_Mitigations
- 2021-07-20 — CWE Content Team — MITRE: updated Related_Attack_Patterns, Relationships
- 2021-10-28 — CWE Content Team — MITRE: updated Relationships
- 2022-04-28 — CWE Content Team — MITRE: updated Relationships
- 2022-06-28 — CWE Content Team — MITRE: updated Observed_Examples, Relationships
- 2022-10-13 — CWE Content Team — MITRE: updated References, Relationships
- 2023-04-27 — CWE Content Team — MITRE: updated References, Relationships
- 2023-06-29 — CWE Content Team — MITRE: updated Mapping_Notes, Relationships
- 2023-10-26 — CWE Content Team — MITRE: updated Observed_Examples
- 2024-07-16 — CWE Content Team — MITRE (4.15, 2024-07-16): updated Observed_Examples
- 2024-11-19 — CWE Content Team — MITRE (4.16, 2024-11-19): updated Relationships
- 2025-04-03 — CWE Content Team — MITRE (4.17, 2025-04-03): updated Common_Consequences, Description, Diagram, Mapping_Notes, Potential_Mitigations, Relationship_Notes, Terminology_Notes
- 2025-09-09 — CWE Content Team — MITRE (4.18, 2025-09-09): updated Detection_Factors, References
- 2025-12-11 — CWE Content Team — MITRE (4.19, 2025-12-11): updated Relationships, Weakness_Ordinalities
