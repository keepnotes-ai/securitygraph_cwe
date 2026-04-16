# Security graph for MITRE CWE

This repository contains a collection of Markdown files that are generated from MITRE CWE.
The markdown files can be imported directly into the `keep` memory system (https://keepnotes.ai)
or viewed using tools such as Obsidian.

The scripts that generate these files are in `src/`.

## Source data

MITRE publishes the source data for CWE:

https://cwe.mitre.org/data/xsd/cwe_schema_latest.xsd 
https://cwe.mitre.org/data/xml/cwec_latest.xml.zip

This data is licensed under the CWE Terms of Use
https://cwe.mitre.org/about/termsofuse.html

## CWE data to Markdown

We extract four portions of the CWE data as Markdown files.
These files cross-reference each other using links in frontmatter.

* CWE Categories
* CWE Views
* CWE entries (the weaknesses)
* CWE References.

### CWE Categories

Properties in frontmatter:
* _id: the category ID, e.g. "CWE-903"
* title: the category name, e.g. "SEP Primary Cluster: Cryptograhpy"
* members: a list of the CWEs that are in this category, formatted as Wikilinks.

The Summary text is the markdown body.

### CWE Views

* _id: the view ID, e.g. "CWE-844"
* title: the category name, e.g. "Weaknesses Addressed by The CERT Oracle Secure Coding Standard for Java (2011)"
* members: a list of the CWEs that are in this view.
* references: a list of the CWE References

The Objective and Audience are combined into the markdown body.

### CWE Reference

* _id: the reference ID, e.g. "REF-1044"
* title: the reference title, e.g. "My Aimful Life"
* _source_uri: the reference URL
* author: the author or authors
* publication_year/month/day: the publication year/month/day
* url_date: (if present)

The URL is duplicated in the markdown body.

### CWE

* _id: the CWE ID, e.g. "CWE-158"
* title: the CWE name, e.g. "Improper Neutralization of Null Byte or NUL Character"
* related: the related weaknesses
* (all other properties execpt for th content history)

The Description becomes the markdown body.  If an Extended Description is present, that is appended to the body.
