#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import re
import shutil
import zipfile
from pathlib import Path
from typing import Any
import xml.etree.ElementTree as ET

NS_CWE = "http://cwe.mitre.org/cwe-7"
NS_XHTML = "http://www.w3.org/1999/xhtml"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate Markdown files from the MITRE CWE XML catalog."
    )
    parser.add_argument(
        "--schema",
        type=Path,
        required=True,
        help="Path to the downloaded CWE XSD file.",
    )
    parser.add_argument(
        "--catalog",
        type=Path,
        required=True,
        help="Path to the downloaded CWE XML ZIP archive.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        required=True,
        help="Base directory that will receive categories/, views/, weaknesses/, and references/.",
    )
    return parser.parse_args()


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def snake_case(name: str) -> str:
    value = name.replace("-", "_")
    value = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", value)
    value = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", value)
    return value.lower()


def singularize(name: str) -> str:
    if name.endswith("ies"):
        return name[:-3] + "y"
    if name.endswith("es") and name[:-2].endswith(("s", "x", "z", "ch", "sh")):
        return name[:-2]
    if name.endswith("s"):
        return name[:-1]
    return name


def normalize_scalar(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def normalize_markdown(text: str) -> str:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").splitlines()]
    cleaned = "\n".join(lines)
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def strip_day_or_month(value: str | None) -> str | None:
    if value is None:
        return None
    return value.lstrip("-")


def element_text(element: ET.Element | None) -> str:
    if element is None:
        return ""
    if any(local_name(child.tag) == "br" for child in element):
        return normalize_markdown(render_markdown(element))
    return normalize_scalar("".join(element.itertext()))


def render_markdown(element: ET.Element | None) -> str:
    if element is None:
        return ""
    parts: list[str] = []
    tag = local_name(element.tag)

    def append_text(text: str | None) -> None:
        if text is None:
            return
        if not text.strip():
            return
        parts.append(text)

    if tag == "br":
        return "\n"

    if tag == "pre":
        content = "".join(element.itertext()).strip("\n")
        return f"\n```\n{content}\n```\n" if content else ""

    if tag == "code" and len(element) == 0:
        content = normalize_scalar(element.text or "")
        return f"`{content}`" if content else ""

    if tag in {"p", "div"}:
        append_text(element.text)
        for child in element:
            parts.append(render_markdown(child))
            append_text(child.tail)
        return "".join(parts).strip() + "\n\n"

    if tag == "ul":
        items = []
        for child in element:
            if local_name(child.tag) == "li":
                item = normalize_markdown(render_markdown(child))
                if item:
                    items.append(f"- {item}")
        return "\n".join(items) + ("\n\n" if items else "")

    if tag == "ol":
        items = []
        index = 1
        for child in element:
            if local_name(child.tag) == "li":
                item = normalize_markdown(render_markdown(child))
                if item:
                    items.append(f"{index}. {item}")
                    index += 1
        return "\n".join(items) + ("\n\n" if items else "")

    if tag == "li":
        append_text(element.text)
        for child in element:
            parts.append(render_markdown(child))
            append_text(child.tail)
        return "".join(parts).strip()

    if tag == "a":
        text = normalize_markdown("".join(element.itertext()))
        href = element.attrib.get("href")
        if href and text:
            return f"[{text}]({href})"
        if href:
            return href
        return text

    if tag in {"strong", "b"}:
        text = normalize_markdown("".join(element.itertext()))
        return f"**{text}**" if text else ""

    if tag in {"em", "i"}:
        text = normalize_markdown("".join(element.itertext()))
        return f"*{text}*" if text else ""

    append_text(element.text)
    for child in element:
        parts.append(render_markdown(child))
        append_text(child.tail)
    return "".join(parts)


def yaml_scalar(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def dump_yaml(value: Any, indent: int = 0) -> str:
    prefix = " " * indent
    if isinstance(value, dict):
        lines: list[str] = []
        for key, item in value.items():
            if isinstance(item, (dict, list)):
                lines.append(f"{prefix}{key}:")
                lines.append(dump_yaml(item, indent + 2))
            elif isinstance(item, str) and "\n" in item:
                lines.append(f"{prefix}{key}: |")
                lines.extend(f"{prefix}  {line}" for line in item.splitlines())
            else:
                lines.append(f"{prefix}{key}: {yaml_scalar(item)}")
        return "\n".join(lines)
    if isinstance(value, list):
        lines = []
        for item in value:
            if isinstance(item, (dict, list)):
                lines.append(f"{prefix}-")
                lines.append(dump_yaml(item, indent + 2))
            elif isinstance(item, str) and "\n" in item:
                lines.append(f"{prefix}- |")
                lines.extend(f"{prefix}  {line}" for line in item.splitlines())
            else:
                lines.append(f"{prefix}- {yaml_scalar(item)}")
        return "\n".join(lines)
    return f"{prefix}{yaml_scalar(value)}"


def write_markdown(path: Path, frontmatter: dict[str, Any], body: str) -> None:
    content = f"---\n{dump_yaml(frontmatter)}\n---\n"
    body = body.strip()
    if body:
        content += f"\n{body}\n"
    else:
        content += "\n"
    path.write_text(content, encoding="utf-8")


def extract_catalog_root(catalog_zip: Path) -> ET.Element:
    with zipfile.ZipFile(catalog_zip) as archive:
        xml_names = [name for name in archive.namelist() if name.endswith(".xml")]
        if not xml_names:
            raise FileNotFoundError(f"No XML file found in archive: {catalog_zip}")
        return ET.fromstring(archive.read(xml_names[0]))


def wikilink(identifier: str, title: str | None = None) -> str:
    if title:
        return f"[[{identifier}|{title}]]"
    return f"[[{identifier}]]"


def extract_reference_links(
    element: ET.Element | None, reference_titles: dict[str, str]
) -> list[str]:
    if element is None:
        return []
    links = []
    for child in element:
        ref_id = child.attrib.get("External_Reference_ID")
        if ref_id:
            links.append(wikilink(ref_id, reference_titles.get(ref_id)))
    return links


def extract_member_links(element: ET.Element | None, cwe_titles: dict[str, str]) -> list[str]:
    if element is None:
        return []
    links = []
    for child in element:
        cwe_id = child.attrib.get("CWE_ID")
        if cwe_id:
            identifier = f"CWE-{cwe_id}"
            links.append(wikilink(identifier, cwe_titles.get(identifier)))
    return links


def extract_related_links(element: ET.Element | None, cwe_titles: dict[str, str]) -> list[str]:
    if element is None:
        return []
    links = []
    for child in element:
        cwe_id = child.attrib.get("CWE_ID")
        if cwe_id:
            identifier = f"CWE-{cwe_id}"
            links.append(wikilink(identifier, cwe_titles.get(identifier)))
    return links


def xml_to_data(element: ET.Element) -> Any:
    element_key = snake_case(local_name(element.tag))
    attrs = {snake_case(key): value for key, value in element.attrib.items()}
    non_xhtml_children = [child for child in element if not child.tag.startswith(f"{{{NS_XHTML}}}")]

    if not non_xhtml_children:
        text = normalize_markdown(render_markdown(element))
        if attrs and text:
            data = dict(attrs)
            data["content"] = text
            return data
        if attrs:
            return attrs
        return text or None

    data: dict[str, Any] = dict(attrs)
    grouped: dict[str, list[Any]] = {}
    for child in non_xhtml_children:
        key = snake_case(local_name(child.tag))
        value = xml_to_data(child)
        if value in (None, "", [], {}):
            continue
        grouped.setdefault(key, []).append(value)

    for key, values in grouped.items():
        data[key] = values[0] if len(values) == 1 else values

    if not attrs and len(grouped) == 1:
        child_key, values = next(iter(grouped.items()))
        if singularize(element_key) == child_key:
            return values[0] if len(values) == 1 else values

    return data


def markdown_section(title: str, body: str) -> str:
    body = body.strip()
    if not body:
        return ""
    return f"## {title}\n\n{body}"


def markdown_text(element: ET.Element | None) -> str:
    return normalize_markdown(render_markdown(element))


def format_label_value(label: str, value: str) -> str:
    return f"**{label}:** {value}"


def bullet_entry(parts: list[str]) -> str:
    lines: list[str] = []
    first = True
    for part in parts:
        block_lines = part.strip().splitlines()
        if not block_lines:
            continue
        for index, line in enumerate(block_lines):
            if first and index == 0:
                lines.append(f"- {line}")
            else:
                lines.append(f"  {line}" if line else "")
        first = False
    return "\n".join(lines)


def build_common_consequences_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Common_Consequences")
    if container is None:
        return ""

    entries = []
    for consequence in container.findall(f"{{{NS_CWE}}}Consequence"):
        parts = []
        scopes = [element_text(item) for item in consequence.findall(f"{{{NS_CWE}}}Scope")]
        impacts = [element_text(item) for item in consequence.findall(f"{{{NS_CWE}}}Impact")]
        note = markdown_text(consequence.find(f"{{{NS_CWE}}}Note"))
        likelihood = element_text(consequence.find(f"{{{NS_CWE}}}Likelihood"))
        if impacts:
            parts.append(format_label_value("Impact", ", ".join(impacts)))
        if scopes:
            parts.append(format_label_value("Scope", ", ".join(scopes)))
        if likelihood:
            parts.append(format_label_value("Likelihood", likelihood))
        if note:
            parts.append(note)
        if parts:
            entries.append(bullet_entry(parts))

    return "\n\n".join(entries)


def build_potential_mitigations_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Potential_Mitigations")
    if container is None:
        return ""

    entries = []
    for mitigation in container.findall(f"{{{NS_CWE}}}Mitigation"):
        parts = []
        phases = [element_text(item) for item in mitigation.findall(f"{{{NS_CWE}}}Phase")]
        description = markdown_text(mitigation.find(f"{{{NS_CWE}}}Description"))
        effectiveness = element_text(mitigation.find(f"{{{NS_CWE}}}Effectiveness"))
        notes = markdown_text(mitigation.find(f"{{{NS_CWE}}}Effectiveness_Notes"))
        if phases:
            parts.append(format_label_value("Phase", ", ".join(phases)))
        if description:
            parts.append(description)
        if effectiveness:
            parts.append(format_label_value("Effectiveness", effectiveness))
        if notes:
            parts.append(format_label_value("Effectiveness Notes", notes))
        if parts:
            entries.append(bullet_entry(parts))

    return "\n\n".join(entries)


def build_background_details_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Background_Details")
    if container is None:
        return ""
    parts = [
        markdown_text(detail)
        for detail in container.findall(f"{{{NS_CWE}}}Background_Detail")
    ]
    return "\n\n".join(part for part in parts if part)


def build_alternate_terms_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Alternate_Terms")
    if container is None:
        return ""

    entries = []
    for term in container.findall(f"{{{NS_CWE}}}Alternate_Term"):
        parts = []
        name = element_text(term.find(f"{{{NS_CWE}}}Term"))
        description = markdown_text(term.find(f"{{{NS_CWE}}}Description"))
        if name:
            parts.append(format_label_value("Term", name))
        if description:
            parts.append(description)
        if parts:
            entries.append(bullet_entry(parts))
    return "\n\n".join(entries)


def build_relationships_body(weakness: ET.Element, cwe_titles: dict[str, str]) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Related_Weaknesses")
    if container is None:
        return ""

    entries = []
    for relation in container.findall(f"{{{NS_CWE}}}Related_Weakness"):
        target_id = relation.attrib.get("CWE_ID")
        if not target_id:
            continue
        target_identifier = f"CWE-{target_id}"
        parts = [format_label_value("Nature", relation.attrib.get("Nature", "Related"))]
        parts.append(format_label_value("Target", wikilink(target_identifier, cwe_titles.get(target_identifier))))
        if relation.attrib.get("View_ID"):
            view_identifier = f"CWE-{relation.attrib['View_ID']}"
            parts.append(
                format_label_value("View", wikilink(view_identifier, cwe_titles.get(view_identifier)))
            )
        if relation.attrib.get("Ordinal"):
            parts.append(format_label_value("Ordinal", relation.attrib["Ordinal"]))
        if relation.attrib.get("Chain_ID"):
            parts.append(format_label_value("Chain", relation.attrib["Chain_ID"]))
        entries.append(bullet_entry(parts))

    return "\n\n".join(entries)


def build_modes_of_introduction_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Modes_Of_Introduction")
    if container is None:
        return ""

    entries = []
    for introduction in container.findall(f"{{{NS_CWE}}}Introduction"):
        parts = []
        phase = element_text(introduction.find(f"{{{NS_CWE}}}Phase"))
        note = markdown_text(introduction.find(f"{{{NS_CWE}}}Note"))
        if phase:
            parts.append(format_label_value("Phase", phase))
        if note:
            parts.append(note)
        if parts:
            entries.append(bullet_entry(parts))

    return "\n\n".join(entries)


def describe_platform(platform: ET.Element) -> str:
    parts = []
    if platform.attrib.get("Name"):
        parts.append(f"Name: {platform.attrib['Name']}")
    if platform.attrib.get("Class"):
        parts.append(f"Class: {platform.attrib['Class']}")
    if platform.attrib.get("Prevalence"):
        parts.append(f"{platform.attrib['Prevalence']} prevalence")
    if platform.attrib.get("CPE_ID"):
        parts.append(f"CPE: {platform.attrib['CPE_ID']}")
    return " ".join(parts).strip()


def build_applicable_platforms_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Applicable_Platforms")
    if container is None:
        return ""

    groups = [
        ("Language", "Languages"),
        ("Operating_System", "Operating Systems"),
        ("Architecture", "Architectures"),
        ("Technology", "Technologies"),
        ("Paradigm", "Paradigms"),
    ]
    sections = []
    for tag, title in groups:
        items = [describe_platform(item) for item in container.findall(f"{{{NS_CWE}}}{tag}")]
        items = [item for item in items if item]
        if items:
            lines = [f"### {title}", ""]
            lines.extend(f"- {item}" for item in items)
            sections.append("\n".join(lines))

    return "\n\n".join(sections)


def build_functional_areas_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Functional_Areas")
    if container is None:
        return ""

    lines = []
    for area in container.findall(f"{{{NS_CWE}}}Functional_Area"):
        value = element_text(area)
        if value:
            lines.append(f"- {value}")
    return "\n".join(lines)


def build_demonstrative_examples_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Demonstrative_Examples")
    if container is None:
        return ""

    examples = []
    for index, example in enumerate(container.findall(f"{{{NS_CWE}}}Demonstrative_Example"), start=1):
        parts = [f"### Example {index}"]
        intro = markdown_text(example.find(f"{{{NS_CWE}}}Intro_Text"))
        if intro:
            parts.append(intro)

        for code in example.findall(f"{{{NS_CWE}}}Example_Code"):
            nature = code.attrib.get("Nature")
            language = code.attrib.get("Language")
            label = []
            if nature:
                label.append(nature)
            if language:
                label.append(language)
            if label:
                parts.append(f"**Example Code ({', '.join(label)}):**")
            body = markdown_text(code)
            if body:
                parts.append(f"```text\n{body}\n```")

        for body_text in example.findall(f"{{{NS_CWE}}}Body_Text"):
            text = markdown_text(body_text)
            if text:
                parts.append(text)

        examples.append("\n\n".join(parts))

    return "\n\n".join(examples)


def build_detection_methods_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Detection_Methods")
    if container is None:
        return ""

    entries = []
    for method in container.findall(f"{{{NS_CWE}}}Detection_Method"):
        parts = []
        method_name = element_text(method.find(f"{{{NS_CWE}}}Method"))
        description = markdown_text(method.find(f"{{{NS_CWE}}}Description"))
        effectiveness = element_text(method.find(f"{{{NS_CWE}}}Effectiveness"))
        if method_name:
            parts.append(format_label_value("Method", method_name))
        if description:
            parts.append(description)
        if effectiveness:
            parts.append(format_label_value("Effectiveness", effectiveness))
        if parts:
            entries.append(bullet_entry(parts))
    return "\n\n".join(entries)


def build_observed_examples_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Observed_Examples")
    if container is None:
        return ""

    entries = []
    for example in container.findall(f"{{{NS_CWE}}}Observed_Example"):
        parts = []
        reference = element_text(example.find(f"{{{NS_CWE}}}Reference"))
        description = markdown_text(example.find(f"{{{NS_CWE}}}Description"))
        link = element_text(example.find(f"{{{NS_CWE}}}Link"))
        if reference:
            parts.append(format_label_value("Reference", reference))
        if description:
            parts.append(description)
        if link:
            parts.append(format_label_value("Link", link))
        if parts:
            entries.append(bullet_entry(parts))
    return "\n\n".join(entries)


def build_weakness_ordinalities_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Weakness_Ordinalities")
    if container is None:
        return ""

    items = []
    for ordinality in container.findall(f"{{{NS_CWE}}}Weakness_Ordinality"):
        value = element_text(ordinality.find(f"{{{NS_CWE}}}Ordinality"))
        description = markdown_text(ordinality.find(f"{{{NS_CWE}}}Description"))
        if value and description:
            items.append(f"- {value}: {description}")
        elif value:
            items.append(f"- {value}")

    return "\n".join(items)


def build_members_list_body(
    container: ET.Element | None,
    cwe_titles: dict[str, str],
    kind_label: str = "Member",
    include_view: bool = True,
) -> str:
    if container is None:
        return ""

    lines = []
    for member in container.findall(f"{{{NS_CWE}}}Has_Member"):
        target_id = member.attrib.get("CWE_ID")
        if not target_id:
            continue
        target_identifier = f"CWE-{target_id}"
        parts = [
            format_label_value(
                kind_label, wikilink(target_identifier, cwe_titles.get(target_identifier))
            )
        ]
        if include_view and member.attrib.get("View_ID"):
            view_identifier = f"CWE-{member.attrib['View_ID']}"
            parts.append(format_label_value("View", wikilink(view_identifier, cwe_titles.get(view_identifier))))
        lines.append(bullet_entry(parts))
    return "\n\n".join(lines)


def build_memberships_body(
    weakness_identifier: str, membership_index: dict[str, list[dict[str, str]]]
) -> str:
    memberships = membership_index.get(weakness_identifier, [])
    if not memberships:
        return ""

    lines = []
    for membership in memberships:
        lines.append(
            "- "
            + " ".join(
                [
                    format_label_value("Nature", "MemberOf"),
                    format_label_value(
                        "Type",
                        membership["kind"],
                    ),
                    format_label_value(
                        "Target",
                        wikilink(membership["identifier"], membership["title"]),
                    ),
                ]
            )
        )
    return "\n".join(lines)


def build_mapping_notes_body(element: ET.Element) -> str:
    mapping_notes = element.find(f"{{{NS_CWE}}}Mapping_Notes")
    if mapping_notes is None:
        return ""

    parts = []
    usage = element_text(mapping_notes.find(f"{{{NS_CWE}}}Usage"))
    rationale = markdown_text(mapping_notes.find(f"{{{NS_CWE}}}Rationale"))
    comments = markdown_text(mapping_notes.find(f"{{{NS_CWE}}}Comments"))
    reasons = [reason.attrib.get("Type", "") for reason in mapping_notes.findall(f"{{{NS_CWE}}}Reasons/{{{NS_CWE}}}Reason")]
    reasons = [reason for reason in reasons if reason]

    if usage:
        parts.append(format_label_value("Usage", usage))
    if reasons:
        parts.append(format_label_value("Reason", ", ".join(reasons)))
    if rationale:
        parts.append(format_label_value("Rationale", rationale))
    if comments:
        parts.append(format_label_value("Comments", comments))

    return "\n\n".join(parts)


def build_related_attack_patterns_body(weakness: ET.Element) -> str:
    container = weakness.find(f"{{{NS_CWE}}}Related_Attack_Patterns")
    if container is None:
        return ""

    lines = []
    for pattern in container.findall(f"{{{NS_CWE}}}Related_Attack_Pattern"):
        capec_id = pattern.attrib.get("CAPEC_ID")
        if capec_id:
            lines.append(f"- CAPEC-{capec_id}")
    return "\n".join(lines)


def build_references_body(
    weakness: ET.Element, reference_details: dict[str, dict[str, Any]]
) -> str:
    container = weakness.find(f"{{{NS_CWE}}}References")
    if container is None:
        return ""

    lines = []
    for reference in container.findall(f"{{{NS_CWE}}}Reference"):
        ref_id = reference.attrib.get("External_Reference_ID")
        if not ref_id:
            continue
        details = reference_details.get(ref_id, {})
        link = wikilink(ref_id, details.get("title"))
        authors = details.get("authors", [])
        url = details.get("url")
        url_date = details.get("url_date")
        parts = [link]
        if authors:
            parts.append(f"by {', '.join(authors)}")
        if url:
            parts.append(url)
        if url_date:
            parts.append(f"(URL validated: {url_date})")
        lines.append("- " + " — ".join(parts))

    return "\n".join(lines)


def build_notes_body(element: ET.Element) -> str:
    container = element.find(f"{{{NS_CWE}}}Notes")
    if container is None:
        return ""

    lines = []
    for note in container.findall(f"{{{NS_CWE}}}Note"):
        note_type = note.attrib.get("Type")
        text = markdown_text(note)
        if note_type and text:
            lines.append(f"- **{note_type}:** {text}")
        elif text:
            lines.append(f"- {text}")
    return "\n\n".join(lines)


def build_content_history_body(element: ET.Element) -> str:
    container = element.find(f"{{{NS_CWE}}}Content_History")
    if container is None:
        return ""

    sections = []

    submissions = []
    for submission in container.findall(f"{{{NS_CWE}}}Submission"):
        date = element_text(submission.find(f"{{{NS_CWE}}}Submission_Date"))
        name = element_text(submission.find(f"{{{NS_CWE}}}Submission_Name"))
        org = element_text(submission.find(f"{{{NS_CWE}}}Submission_Organization"))
        version = element_text(submission.find(f"{{{NS_CWE}}}Submission_Version"))
        release_date = element_text(submission.find(f"{{{NS_CWE}}}Submission_ReleaseDate"))
        parts = [part for part in (date, name, org) if part]
        extra = [part for part in (version, release_date) if part]
        line = " — ".join(parts)
        if extra:
            line += f" ({', '.join(extra)})"
        if line:
            submissions.append(f"- {line}")
    if submissions:
        sections.append("### Submissions\n\n" + "\n".join(submissions))

    modifications = []
    for modification in container.findall(f"{{{NS_CWE}}}Modification"):
        date = element_text(modification.find(f"{{{NS_CWE}}}Modification_Date"))
        name = element_text(modification.find(f"{{{NS_CWE}}}Modification_Name"))
        org = element_text(modification.find(f"{{{NS_CWE}}}Modification_Organization"))
        comment = element_text(modification.find(f"{{{NS_CWE}}}Modification_Comment"))
        version = element_text(modification.find(f"{{{NS_CWE}}}Modification_Version"))
        release_date = element_text(modification.find(f"{{{NS_CWE}}}Modification_ReleaseDate"))
        parts = [part for part in (date, name, org) if part]
        extra = [part for part in (version, release_date) if part]
        line = " — ".join(parts)
        if extra:
            line += f" ({', '.join(extra)})"
        if comment:
            line += f": {comment}"
        if line:
            modifications.append(f"- {line}")
    if modifications:
        sections.append("### Modifications\n\n" + "\n".join(modifications))

    return "\n\n".join(sections)


def build_category_frontmatter(
    category: ET.Element, cwe_titles: dict[str, str], reference_titles: dict[str, str]
) -> dict[str, Any]:
    frontmatter: dict[str, Any] = {
        "_id": f"CWE-{category.attrib['ID']}",
        "title": category.attrib["Name"],
    }
    members = extract_member_links(category.find(f"{{{NS_CWE}}}Relationships"), cwe_titles)
    if members:
        frontmatter["members"] = members
    references = extract_reference_links(
        category.find(f"{{{NS_CWE}}}References"), reference_titles
    )
    if references:
        frontmatter["references"] = references
    return frontmatter


def build_view_frontmatter(
    view: ET.Element, cwe_titles: dict[str, str], reference_titles: dict[str, str]
) -> dict[str, Any]:
    frontmatter: dict[str, Any] = {
        "_id": f"CWE-{view.attrib['ID']}",
        "title": view.attrib["Name"],
    }
    members = extract_member_links(view.find(f"{{{NS_CWE}}}Members"), cwe_titles)
    if members:
        frontmatter["members"] = members
    references = extract_reference_links(
        view.find(f"{{{NS_CWE}}}References"), reference_titles
    )
    if references:
        frontmatter["references"] = references
    return frontmatter


def build_reference_frontmatter(reference: ET.Element) -> dict[str, Any]:
    frontmatter: dict[str, Any] = {
        "_id": reference.attrib["Reference_ID"],
        "title": element_text(reference.find(f"{{{NS_CWE}}}Title")),
    }

    authors = [element_text(author) for author in reference.findall(f"{{{NS_CWE}}}Author")]
    authors = [author for author in authors if author]
    if authors:
        frontmatter["author"] = authors[0] if len(authors) == 1 else authors

    url = element_text(reference.find(f"{{{NS_CWE}}}URL"))
    if url:
        frontmatter["_source_uri"] = url

    publication_year = element_text(reference.find(f"{{{NS_CWE}}}Publication_Year"))
    if publication_year:
        frontmatter["publication_year"] = publication_year

    publication_month = strip_day_or_month(
        element_text(reference.find(f"{{{NS_CWE}}}Publication_Month")) or None
    )
    if publication_month:
        frontmatter["publication_month"] = publication_month

    publication_day = strip_day_or_month(
        element_text(reference.find(f"{{{NS_CWE}}}Publication_Day")) or None
    )
    if publication_day:
        frontmatter["publication_day"] = publication_day

    url_date = element_text(reference.find(f"{{{NS_CWE}}}URL_Date"))
    if url_date:
        frontmatter["url_date"] = url_date

    return frontmatter


def build_weakness_frontmatter(
    weakness: ET.Element, cwe_titles: dict[str, str], reference_titles: dict[str, str]
) -> dict[str, Any]:
    frontmatter: dict[str, Any] = {
        "_id": f"CWE-{weakness.attrib['ID']}",
        "title": weakness.attrib["Name"],
    }

    related = extract_related_links(
        weakness.find(f"{{{NS_CWE}}}Related_Weaknesses"), cwe_titles
    )
    if related:
        frontmatter["related"] = related

    excluded_tags = {
        "Description",
        "Extended_Description",
        "Content_History",
        "Related_Weaknesses",
        "Weakness_Ordinalities",
        "Applicable_Platforms",
        "Modes_Of_Introduction",
        "Common_Consequences",
        "Potential_Mitigations",
        "Demonstrative_Examples",
        "Mapping_Notes",
        "Observed_Examples",
        "Detection_Methods",
        "Notes",
        "Alternate_Terms",
        "Functional_Areas",
        "Background_Details",
    }

    for attribute_name, attribute_value in weakness.attrib.items():
        if attribute_name in {"ID", "Name"}:
            continue
        frontmatter[snake_case(attribute_name)] = attribute_value

    for child in weakness:
        tag = local_name(child.tag)
        if tag in excluded_tags:
            continue
        key = snake_case(tag)
        if tag == "References":
            value = extract_reference_links(child, reference_titles)
        else:
            value = xml_to_data(child)
        if value in (None, "", [], {}):
            continue
        frontmatter[key] = value

    return frontmatter


def build_category_body(category: ET.Element) -> str:
    return normalize_markdown(render_markdown(category.find(f"{{{NS_CWE}}}Summary")))


def build_view_body(
    view: ET.Element,
    cwe_titles: dict[str, str],
) -> str:
    parts = []

    objective = markdown_text(view.find(f"{{{NS_CWE}}}Objective"))
    if objective:
        parts.append(markdown_section("Objective", objective))

    audience = view.find(f"{{{NS_CWE}}}Audience")
    if audience is not None:
        lines = []
        for stakeholder in audience.findall(f"{{{NS_CWE}}}Stakeholder"):
            stakeholder_type = element_text(stakeholder.find(f"{{{NS_CWE}}}Type"))
            description = markdown_text(stakeholder.find(f"{{{NS_CWE}}}Description"))
            if stakeholder_type and description:
                lines.append(f"- **{stakeholder_type}:** {description}")
            elif stakeholder_type:
                lines.append(f"- {stakeholder_type}")
            elif description:
                lines.append(f"- {description}")
        if lines:
            parts.append(markdown_section("Audience", "\n\n".join(lines)))

    relationships = build_members_list_body(
        view.find(f"{{{NS_CWE}}}Members"), cwe_titles, include_view=False
    )
    if relationships:
        parts.append(markdown_section("Relationships", relationships))

    notes = build_notes_body(view)
    if notes:
        parts.append(markdown_section("Notes", notes))

    mapping_notes = build_mapping_notes_body(view)
    if mapping_notes:
        parts.append(markdown_section("Vulnerability Mapping Notes", mapping_notes))

    content_history = build_content_history_body(view)
    if content_history:
        parts.append(markdown_section("Content History", content_history))

    return "\n\n".join(part for part in parts if part).strip()


def build_reference_body(reference: ET.Element) -> str:
    return element_text(reference.find(f"{{{NS_CWE}}}URL"))


def build_weakness_body(
    weakness: ET.Element,
    cwe_titles: dict[str, str],
    reference_details: dict[str, dict[str, Any]],
    membership_index: dict[str, list[dict[str, str]]],
) -> str:
    weakness_identifier = f"CWE-{weakness.attrib['ID']}"
    parts = []
    description = normalize_markdown(render_markdown(weakness.find(f"{{{NS_CWE}}}Description")))
    if description:
        parts.append(markdown_section("Description", description))

    extended = normalize_markdown(
        render_markdown(weakness.find(f"{{{NS_CWE}}}Extended_Description"))
    )
    if extended:
        parts.append(markdown_section("Extended Description", extended))

    background_details = build_background_details_body(weakness)
    if background_details:
        parts.append(markdown_section("Background Details", background_details))

    alternate_terms = build_alternate_terms_body(weakness)
    if alternate_terms:
        parts.append(markdown_section("Alternate Terms", alternate_terms))

    common_consequences = build_common_consequences_body(weakness)
    if common_consequences:
        parts.append(markdown_section("Common Consequences", common_consequences))

    detection_methods = build_detection_methods_body(weakness)
    if detection_methods:
        parts.append(markdown_section("Detection Methods", detection_methods))

    potential_mitigations = build_potential_mitigations_body(weakness)
    if potential_mitigations:
        parts.append(markdown_section("Potential Mitigations", potential_mitigations))

    relationships = build_relationships_body(weakness, cwe_titles)
    if relationships:
        parts.append(markdown_section("Relationships", relationships))

    modes_of_introduction = build_modes_of_introduction_body(weakness)
    if modes_of_introduction:
        parts.append(markdown_section("Modes Of Introduction", modes_of_introduction))

    applicable_platforms = build_applicable_platforms_body(weakness)
    if applicable_platforms:
        parts.append(markdown_section("Applicable Platforms", applicable_platforms))

    functional_areas = build_functional_areas_body(weakness)
    if functional_areas:
        parts.append(markdown_section("Functional Areas", functional_areas))

    demonstrative_examples = build_demonstrative_examples_body(weakness)
    if demonstrative_examples:
        parts.append(markdown_section("Demonstrative Examples", demonstrative_examples))

    observed_examples = build_observed_examples_body(weakness)
    if observed_examples:
        parts.append(markdown_section("Observed Examples", observed_examples))

    ordinalities = build_weakness_ordinalities_body(weakness)
    if ordinalities:
        parts.append(markdown_section("Weakness Ordinalities", ordinalities))

    memberships = build_memberships_body(weakness_identifier, membership_index)
    if memberships:
        parts.append(markdown_section("Memberships", memberships))

    mapping_notes = build_mapping_notes_body(weakness)
    if mapping_notes:
        parts.append(markdown_section("Vulnerability Mapping Notes", mapping_notes))

    related_attack_patterns = build_related_attack_patterns_body(weakness)
    if related_attack_patterns:
        parts.append(markdown_section("Related Attack Patterns", related_attack_patterns))

    references = build_references_body(weakness, reference_details)
    if references:
        parts.append(markdown_section("References", references))

    notes = build_notes_body(weakness)
    if notes:
        parts.append(markdown_section("Notes", notes))

    content_history = build_content_history_body(weakness)
    if content_history:
        parts.append(markdown_section("Content History", content_history))

    return "\n\n".join(parts).strip()


def build_reference_details(root: ET.Element) -> dict[str, dict[str, Any]]:
    details: dict[str, dict[str, Any]] = {}
    refs = root.find(f"{{{NS_CWE}}}External_References")
    if refs is None:
        return details

    for reference in refs:
        identifier = reference.attrib["Reference_ID"]
        authors = [
            element_text(author)
            for author in reference.findall(f"{{{NS_CWE}}}Author")
            if element_text(author)
        ]
        details[identifier] = {
            "title": element_text(reference.find(f"{{{NS_CWE}}}Title")),
            "authors": authors,
            "url": element_text(reference.find(f"{{{NS_CWE}}}URL")),
            "url_date": element_text(reference.find(f"{{{NS_CWE}}}URL_Date")),
        }
    return details


def build_membership_index(root: ET.Element, cwe_titles: dict[str, str]) -> dict[str, list[dict[str, str]]]:
    memberships: dict[str, list[dict[str, str]]] = {}

    categories = root.find(f"{{{NS_CWE}}}Categories")
    if categories is not None:
        for category in categories.findall(f"{{{NS_CWE}}}Category"):
            category_identifier = f"CWE-{category.attrib['ID']}"
            category_title = cwe_titles.get(category_identifier, category.attrib["Name"])
            relationships = category.find(f"{{{NS_CWE}}}Relationships")
            if relationships is None:
                continue
            for member in relationships.findall(f"{{{NS_CWE}}}Has_Member"):
                target_id = member.attrib.get("CWE_ID")
                if not target_id:
                    continue
                target_identifier = f"CWE-{target_id}"
                memberships.setdefault(target_identifier, []).append(
                    {
                        "kind": "Category",
                        "identifier": category_identifier,
                        "title": category_title,
                    }
                )

    views = root.find(f"{{{NS_CWE}}}Views")
    if views is not None:
        for view in views.findall(f"{{{NS_CWE}}}View"):
            view_identifier = f"CWE-{view.attrib['ID']}"
            view_title = cwe_titles.get(view_identifier, view.attrib["Name"])
            members = view.find(f"{{{NS_CWE}}}Members")
            if members is None:
                continue
            for member in members.findall(f"{{{NS_CWE}}}Has_Member"):
                target_id = member.attrib.get("CWE_ID")
                if not target_id:
                    continue
                target_identifier = f"CWE-{target_id}"
                memberships.setdefault(target_identifier, []).append(
                    {
                        "kind": "View",
                        "identifier": view_identifier,
                        "title": view_title,
                    }
                )

    for items in memberships.values():
        items.sort(key=lambda item: (item["kind"], item["identifier"]))

    return memberships


def build_title_maps(root: ET.Element) -> tuple[dict[str, str], dict[str, str]]:
    cwe_titles: dict[str, str] = {}
    for section in ("Weaknesses", "Categories", "Views"):
        container = root.find(f"{{{NS_CWE}}}{section}")
        if container is None:
            continue
        for child in container:
            identifier = f"CWE-{child.attrib['ID']}"
            cwe_titles[identifier] = child.attrib["Name"]

    reference_titles: dict[str, str] = {}
    refs = root.find(f"{{{NS_CWE}}}External_References")
    if refs is not None:
        for reference in refs:
            reference_titles[reference.attrib["Reference_ID"]] = element_text(
                reference.find(f"{{{NS_CWE}}}Title")
            )

    return cwe_titles, reference_titles


def generate_markdown(root: ET.Element, out_dir: Path) -> dict[str, int]:
    cwe_titles, reference_titles = build_title_maps(root)
    reference_details = build_reference_details(root)
    membership_index = build_membership_index(root, cwe_titles)

    categories_dir = out_dir / "categories"
    views_dir = out_dir / "views"
    weaknesses_dir = out_dir / "weaknesses"
    references_dir = out_dir / "references"

    for directory in (categories_dir, views_dir, weaknesses_dir, references_dir):
        if directory.exists():
            shutil.rmtree(directory)

    for directory in (categories_dir, views_dir, weaknesses_dir, references_dir):
        directory.mkdir(parents=True, exist_ok=True)

    counts = {
        "categories": 0,
        "views": 0,
        "weaknesses": 0,
        "references": 0,
    }

    for category in root.findall(f"{{{NS_CWE}}}Categories/{{{NS_CWE}}}Category"):
        identifier = f"CWE-{category.attrib['ID']}"
        write_markdown(
            categories_dir / f"{identifier}.md",
            build_category_frontmatter(category, cwe_titles, reference_titles),
            build_category_body(category),
        )
        counts["categories"] += 1

    for view in root.findall(f"{{{NS_CWE}}}Views/{{{NS_CWE}}}View"):
        identifier = f"CWE-{view.attrib['ID']}"
        write_markdown(
            views_dir / f"{identifier}.md",
            build_view_frontmatter(view, cwe_titles, reference_titles),
            build_view_body(view, cwe_titles),
        )
        counts["views"] += 1

    for weakness in root.findall(f"{{{NS_CWE}}}Weaknesses/{{{NS_CWE}}}Weakness"):
        identifier = f"CWE-{weakness.attrib['ID']}"
        write_markdown(
            weaknesses_dir / f"{identifier}.md",
            build_weakness_frontmatter(weakness, cwe_titles, reference_titles),
            build_weakness_body(weakness, cwe_titles, reference_details, membership_index),
        )
        counts["weaknesses"] += 1

    for reference in root.findall(
        f"{{{NS_CWE}}}External_References/{{{NS_CWE}}}External_Reference"
    ):
        identifier = reference.attrib["Reference_ID"]
        write_markdown(
            references_dir / f"{identifier}.md",
            build_reference_frontmatter(reference),
            build_reference_body(reference),
        )
        counts["references"] += 1

    return counts


def main() -> None:
    args = parse_args()

    if not args.schema.exists():
        raise FileNotFoundError(f"Missing schema file: {args.schema}")
    if not args.catalog.exists():
        raise FileNotFoundError(f"Missing catalog archive: {args.catalog}")

    root = extract_catalog_root(args.catalog)
    counts = generate_markdown(root, args.out)
    print(
        "Generated "
        f"{counts['categories']} categories, "
        f"{counts['views']} views, "
        f"{counts['weaknesses']} weaknesses, and "
        f"{counts['references']} references in {args.out}"
    )


if __name__ == "__main__":
    main()
