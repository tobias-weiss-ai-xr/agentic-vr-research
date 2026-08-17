#!/usr/bin/env python3
"""Validate papers.yaml for schema, duplicates, URL normalization, and taxonomy correctness."""

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

TODAY = datetime.now()

import yaml

VALID_AGENT_TYPES = {"npc-character", "embodied-agent", "planning-agent", "multi-agent"}
VALID_ENVIRONMENTS = {"vr-xr", "game-engine", "simulated", "mixed-reality"}
VALID_CAPABILITIES = {
    "perception",
    "navigation",
    "dialogue",
    "social",
    "generative",
    "planning",
}

ARXIV_ID_PATTERN = re.compile(r"(\d{4}\.\d{4,5})(v\d+)?")
ARXIV_URL_PATTERN = re.compile(r"^https://arxiv\.org/abs/\d{4}\.\d{4,5}$")
ARXIV_DOI_PATTERN = re.compile(r"doi\.org/10\.48550/arXiv\.", re.IGNORECASE)
DATE_PATTERN = re.compile(r"^\d{4}-(0[1-9]|1[0-2])$")
URL_PATTERN = re.compile(r"^https://")
LATEX_PATTERNS = [
    re.compile(r"\$\{.*?\}"),
    re.compile(r"\\\("),
    re.compile(r"\\\)"),
    re.compile(r"\^\d"),
]


def normalize_arxiv_url(url):
    """Normalize an arXiv URL to canonical https://arxiv.org/abs/XXXX form."""
    match = ARXIV_ID_PATTERN.search(url)
    if match:
        return f"https://arxiv.org/abs/{match.group(1)}"
    return url


def is_arxiv_url(url):
    """Check if a URL points to arXiv."""
    return "arxiv.org" in url or bool(ARXIV_DOI_PATTERN.search(url))


def validate_papers(data, fix=False):
    """Validate all papers in the dataset.

    Returns (errors, warnings, fixed_count).
    """
    errors = []
    warnings = []
    fixed = 0
    seen = {}
    papers = data.get("papers", [])

    if not papers:
        errors.append("papers.yaml contains no papers under the 'papers' key")
        return errors, warnings, fixed

    for i, paper in enumerate(papers):
        title = paper.get("title", "")
        prefix = f"[#{i + 1}] '{title}': " if title else f"[#{i + 1}] "

        required_fields = (
            "title",
            "date",
            "url",
            "agent_type",
            "environment",
            "capability",
        )
        for field in required_fields:
            if not paper.get(field):
                errors.append(f"{prefix}missing required field '{field}'")

        at = paper.get("agent_type", "")
        if at and at not in VALID_AGENT_TYPES:
            errors.append(
                f"{prefix}invalid agent_type '{at}' — must be one of {sorted(VALID_AGENT_TYPES)}"
            )

        env = paper.get("environment", "")
        if env and env not in VALID_ENVIRONMENTS:
            errors.append(
                f"{prefix}invalid environment '{env}' — must be one of {sorted(VALID_ENVIRONMENTS)}"
            )

        cap = paper.get("capability", "")
        if cap and cap not in VALID_CAPABILITIES:
            errors.append(
                f"{prefix}invalid capability '{cap}' — must be one of {sorted(VALID_CAPABILITIES)}"
            )

        date = paper.get("date", "")
        if date and not DATE_PATTERN.match(date):
            errors.append(
                f"{prefix}invalid date '{date}' — must be YYYY-MM format with month 01-12"
            )
        elif date:
            # QUALITY GATE: papers must not be dated in the future
            _y, _m = int(date[:4]), int(date[5:7])
            if (_y, _m) > (TODAY.year, TODAY.month):
                errors.append(
                    f"{prefix}future date '{date}' — papers cannot be dated after today ({TODAY:%Y-%m})"
                )

        url = paper.get("url", "")
        if url:
            if not URL_PATTERN.match(url):
                errors.append(f"{prefix}URL must start with https:// — got '{url}'")
            if is_arxiv_url(url) and not ARXIV_URL_PATTERN.match(url):
                if fix:
                    paper["url"] = normalize_arxiv_url(url)
                    fixed += 1
                else:
                    errors.append(
                        f"{prefix}arXiv URL not normalized — use https://arxiv.org/abs/XXXX format, got '{url}'"
                    )

        key = (title.strip().lower(), at, env, cap)
        if key in seen:
            errors.append(
                f"{prefix}duplicate entry (same title/agent_type/environment/capability as #{seen[key] + 1})"
            )
        else:
            seen[key] = i

        if title:
            for pattern in LATEX_PATTERNS:
                if pattern.search(title):
                    warnings.append(
                        f"{prefix}title contains possible LaTeX artifact: '{pattern.search(title).group()}'"
                    )

        code_url = paper.get("code_url", "")
        if code_url and not code_url.startswith(("https://", "http://")):
            errors.append(
                f"{prefix}code_url must start with http(s):// — got '{code_url}'"
            )

        project_url = paper.get("project_url", "")
        if project_url and not project_url.startswith(("https://", "http://")):
            errors.append(
                f"{prefix}project_url must start with http(s):// — got '{project_url}'"
            )

    return errors, warnings, fixed


def main():
    parser = argparse.ArgumentParser(description="Validate papers.yaml")
    parser.add_argument(
        "--fix", action="store_true", help="Auto-fix URL normalization issues"
    )
    args = parser.parse_args()

    yaml_path = Path(__file__).resolve().parent.parent / "papers.yaml"
    if not yaml_path.exists():
        print(f"ERROR: {yaml_path} not found", flush=True)
        sys.exit(1)

    with open(yaml_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    errors, warnings, fixed = validate_papers(data, fix=args.fix)

    if errors:
        print("ERRORS:", flush=True)
        for e in errors:
            print(f"  - {e}", flush=True)

    if warnings:
        print("WARNINGS:", flush=True)
        for w in warnings:
            print(f"  - {w}", flush=True)

    if fixed > 0:
        with open(yaml_path, "w", encoding="utf-8") as f:
            yaml.dump(
                data, f, default_flow_style=False, allow_unicode=True, sort_keys=False
            )
        print(f"FIXED: {fixed} URL(s) normalized", flush=True)

    if not errors and not warnings:
        print(
            f"OK: All {len(data.get('papers', []))} papers passed validation",
            flush=True,
        )
    elif not errors:
        print(
            f"OK: All {len(data.get('papers', []))} papers passed validation (with warnings)",
            flush=True,
        )

    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
