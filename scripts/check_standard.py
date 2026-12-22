#!/usr/bin/env python3
"""
Validateur officiel de Notion Design Standard (v2.0).
Sans dependance externe. Verifie :
1. Integrite du depot (liens internes Markdown, rules.json, schemas SVG, absence de secrets).
2. Regles stylistiques strictes (zero emoji, zero tiret cadratin/demi-cadratin).
3. Mode --check <fichier.md> pour auditer n'importe quel livrable IA avant remise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SVG_NS = "{http://www.w3.org/2000/svg}"

EMOJI_RANGES = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F900-\U0001F9FF"
    "\U0001FA70-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+",
    flags=re.UNICODE,
)

FORBIDDEN_DASHES = ("\u2014", "\u2013")

SECRET_PATTERNS = [
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "GitHub token"),
    (re.compile(r"secret_[A-Za-z0-9]{20,}"), "Notion secret"),
    (re.compile(r"ntn_[A-Za-z0-9]{20,}"), "Notion token"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "Private key"),
]


def anchor_slug(heading: str) -> str:
    cleaned = "".join(
        ch
        for ch in heading.lower()
        if ch in " -_" or unicodedata.category(ch)[0] in {"L", "N"}
    )
    return cleaned.replace(" ", "-")


def scan_text_rules(text: str, label: str, errors: list[str], allow_arrow: bool = True) -> None:
    for idx, line in enumerate(text.splitlines(), start=1):
        if EMOJI_RANGES.search(line):
            errors.append(f"{label}:{idx}: emoji interdit detecte")
        for dash in FORBIDDEN_DASHES:
            if dash in line:
                name = "tiret cadratin" if dash == "\u2014" else "demi-cadratin"
                errors.append(f"{label}:{idx}: {name} interdit detecte")
        for pat, pat_name in SECRET_PATTERNS:
            if pat.search(line):
                errors.append(f"{label}:{idx}: secret potentiel ({pat_name})")
        if not allow_arrow and "\u2197" in line:
            errors.append(f"{label}:{idx}: fleche de renvoi @Page (U+2197) detectee")


def check_links_in_file(md_path: Path, errors: list[str]) -> None:
    rel = md_path.relative_to(ROOT).as_posix()
    text = md_path.read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if re.match(r"^[a-zA-Z][\w+.-]*:", link):
            continue
        target_str, _, fragment = unquote(link).partition("#")
        target = (md_path.parent / target_str).resolve() if target_str else md_path.resolve()
        if not target.is_relative_to(ROOT):
            errors.append(f"{rel}: lien sortant du depot interdit: {link}")
            continue
        if not target.exists():
            errors.append(f"{rel}: fichier cible manquant: {link}")
            continue
        if fragment and target.is_file() and target.suffix == ".md":
            headings = re.findall(
                r"^#{1,6} (.+)$", target.read_text(encoding="utf-8"), flags=re.M
            )
            valid_anchors = {anchor_slug(h) for h in headings}
            if fragment not in valid_anchors:
                errors.append(f"{rel}: ancre introuvable: {link}")


def audit_repository() -> int:
    errors: list[str] = []

    required_files = [
        "SKILL.md",
        "AGENTS.md",
        "README.md",
        "DECISIONS.md",
        "rules/01-organisation-et-utilite.md",
        "rules/02-cockpit-sidebar-et-scroll.md",
        "rules/03-design-icones-textes-et-visuels.md",
        "rules/04-protocole-notion-mcp-browser-et-qa.md",
        "rules/05-vente-visuels-et-livraison.md",
        "rules/06-auto-correction-et-evolution.md",
        "rules/07-design-transversal-web-visuels-flyers.md",
        "rules/rules.json",
        "blueprints/modeles-prets.md",
        "assets/cockpit-sidebar.svg",
        "assets/regles-visuelles.svg",
    ]
    for rel in required_files:
        if not (ROOT / rel).exists():
            errors.append(f"Fichier obligatoire manquant: {rel}")

    rules_file = ROOT / "rules" / "rules.json"
    rules_count = 0
    if rules_file.exists():
        try:
            data = json.loads(rules_file.read_text(encoding="utf-8"))
            rules = data.get("rules", [])
            rules_count = len(rules)
            seen: set[str] = set()
            for r in rules:
                rid = r.get("id", "")
                if not re.fullmatch(r"RGL-\d{3}", rid) or rid in seen:
                    errors.append(f"rules.json: ID invalide ou duplique: {rid}")
                seen.add(rid)
                canonical = r.get("canonical", "")
                if not canonical or not (ROOT / canonical).exists():
                    errors.append(f"rules.json: canonical manquant pour {rid}: {canonical}")
        except json.JSONDecodeError as exc:
            errors.append(f"rules.json invalide: {exc}")

    md_files = sorted(ROOT.rglob("*.md"))
    for md in md_files:
        if ".git" in md.parts:
            continue
        rel = md.relative_to(ROOT).as_posix()
        check_links_in_file(md, errors)
        scan_text_rules(md.read_text(encoding="utf-8"), rel, errors)

    svg_files = sorted((ROOT / "assets").glob("*.svg")) if (ROOT / "assets").exists() else []
    for svg_path in svg_files:
        rel = svg_path.relative_to(ROOT).as_posix()
        try:
            tree = ET.parse(svg_path)
            root_el = tree.getroot()
            if root_el.tag != SVG_NS + "svg" or not root_el.get("viewBox"):
                errors.append(f"{rel}: balise <svg> ou viewBox invalide")
            if not root_el.findtext(SVG_NS + "title") or not root_el.findtext(SVG_NS + "desc"):
                errors.append(f"{rel}: <title> ou <desc> manquant")
            scan_text_rules(svg_path.read_text(encoding="utf-8"), rel, errors)
        except ET.ParseError as exc:
            errors.append(f"{rel}: XML SVG invalide: {exc}")

    if errors:
        print("ECHEC AUDIT:", file=sys.stderr)
        for err in errors:
            print(f" - {err}", file=sys.stderr)
        return 1

    print(
        f"OK: {len(md_files)} fichiers Markdown, {rules_count} regles, {len(svg_files)} schemas SVG, 0 emoji, 0 tiret cadratin."
    )
    return 0


def audit_target_file(target_path: Path) -> int:
    if not target_path.exists():
        print(f"Fichier introuvable: {target_path}", file=sys.stderr)
        return 1
    errors: list[str] = []
    scan_text_rules(
        target_path.read_text(encoding="utf-8"),
        str(target_path),
        errors,
        allow_arrow=False,
    )
    if errors:
        print(f"ECHEC CONTROLE ({target_path}):", file=sys.stderr)
        for err in errors:
            print(f" - {err}", file=sys.stderr)
        return 1
    print(f"OK ({target_path}): 0 emoji, 0 tiret cadratin, 0 fleche @Page, 0 secret.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Notion Design Standard v2.0")
    parser.add_argument(
        "--check",
        type=Path,
        default=None,
        help="Auditer un fichier Markdown/export externe contre les regles strictes.",
    )
    args = parser.parse_args()
    if args.check is not None:
        return audit_target_file(args.check)
    return audit_repository()


if __name__ == "__main__":
    sys.exit(main())
