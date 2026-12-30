#!/usr/bin/env python3
"""Generate README.md and docs/papers.json from papers.yaml."""

STATS_ONLY = False  # Set True to skip full paper list generation
import argparse
import json
import sys
from pathlib import Path

import yaml

AGENT_TYPE_DISPLAY = {
    "npc-character": "NPC Characters",
    "embodied-agent": "Embodied Agents",
    "planning-agent": "Planning Agents",
    "multi-agent": "Multi-Agent Systems",
}

ENVIRONMENT_DISPLAY = {
    "vr-xr": "VR / XR",
    "game-engine": "Game Engine",
    "simulated": "Simulated",
    "mixed-reality": "Mixed Reality",
}

CAPABILITY_DISPLAY = {
    "perception": "Perception",
    "navigation": "Navigation",
    "dialogue": "Dialogue",
    "social": "Social",
    "generative": "Generative",
    "planning": "Planning",
}

AGENT_TYPE_ORDER = ["npc-character", "embodied-agent", "planning-agent", "multi-agent"]
ENVIRONMENT_ORDER = ["vr-xr", "game-engine", "simulated", "mixed-reality"]
CAPABILITY_ORDER = [
    "perception",
    "navigation",
    "dialogue",
    "social",
    "generative",
    "planning",
]

START_MARKER = "<!-- PAPER_LIST_START -->"
END_MARKER = "<!-- PAPER_LIST_END -->"


def github_anchor(text):
    """Convert heading text to a GitHub-style anchor."""
    anchor = text.lower()
    chars = [ch for ch in anchor if ch.isalnum() or ch in " -"]
    anchor = "".join(chars)
    anchor = anchor.replace(" ", "-")
    anchor = anchor.strip("-")
    return anchor


def load_papers(path):
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data.get("papers", [])


def render_toc(papers):
    """Dual-index table of contents with paper counts."""
    lines = []

    lines.append("### Browse by Agent Type")
    lines.append("")
    for at in AGENT_TYPE_ORDER:
        count = sum(1 for p in papers if p.get("agent_type") == at)
        if count > 0:
            anchor = github_anchor(AGENT_TYPE_DISPLAY[at])
            lines.append(f"- [{AGENT_TYPE_DISPLAY[at]}](#{anchor}) ({count} papers)")
    lines.append("")

    lines.append("### Browse by Environment")
    lines.append("")
    for env in ENVIRONMENT_ORDER:
        count = sum(1 for p in papers if p.get("environment") == env)
        if count > 0:
            anchor = github_anchor(ENVIRONMENT_DISPLAY[env])
            lines.append(f"- [{ENVIRONMENT_DISPLAY[env]}](#{anchor}) ({count} papers)")
    lines.append("")

    return "\n".join(lines)


def render_paper_list(papers):
    lines = [START_MARKER, ""]

    # Dual-index TOC
    lines.append(render_toc(papers))

    for at in AGENT_TYPE_ORDER:
        at_papers = [p for p in papers if p.get("agent_type") == at]
        if not at_papers:
            continue

        lines.append(f"### {AGENT_TYPE_DISPLAY[at]}")
        lines.append("")

        for env in ENVIRONMENT_ORDER:
            env_papers = [p for p in at_papers if p.get("environment") == env]
            if not env_papers:
                continue

            lines.append(f"#### {ENVIRONMENT_DISPLAY[env]}")
            lines.append("")

            for cap in CAPABILITY_ORDER:
                cap_papers = [p for p in env_papers if p.get("capability") == cap]
                if not cap_papers:
                    continue

                lines.append(f"##### {CAPABILITY_DISPLAY[cap]}")
                lines.append("")

                sorted_papers = sorted(
                    cap_papers, key=lambda p: p.get("date", ""), reverse=True
                )
                for p in sorted_papers:
                    date_display = p["date"].replace("-", "/")
                    title = p["title"]
                    url = p.get("url", "")
                    venue = p.get("venue", "")

                    entry = f"- [{date_display}] **{title}**"
                    if venue:
                        entry += f" *{venue}*"
                    if url:
                        entry += f" [[paper]({url})]"
                    code_url = p.get("code_url", "")
                    if code_url:
                        entry += f" [[code]({code_url})]"

                    at_tag = p.get("agent_type", "")
                    env_tag = p.get("environment", "")
                    cap_tag = p.get("capability", "")
                    entry += f" `#{at_tag}` `#{env_tag}` `#{cap_tag}`"

                    lines.append(entry)

                lines.append("")

        # Back-to-top link
        lines.append("[⬆ Back to top](#paper-list)")
        lines.append("")

    lines.append(END_MARKER)
    return "\n".join(lines)


def generate_readme(papers, readme_path, check_mode=False):
    if not readme_path.exists():
        print(
            f"Error: {readme_path} does not exist. Create a README.md with {START_MARKER} and {END_MARKER} markers.",
            file=sys.stderr,
        )
        sys.exit(1)

    readme_text = readme_path.read_text(encoding="utf-8")

    start_idx = readme_text.find(START_MARKER)
    end_idx = readme_text.find(END_MARKER)

    if start_idx == -1 or end_idx == -1:
        print(
            f"Error: Could not find {START_MARKER} or {END_MARKER} in {readme_path}",
            file=sys.stderr,
        )
        sys.exit(1)

    before = readme_text[:start_idx]
    after = readme_text[end_idx + len(END_MARKER) :]

    generated_list = render_paper_list(papers)
    new_readme = before + generated_list + after

    if check_mode:
        if new_readme == readme_text:
            print("README.md is up-to-date.")
            sys.exit(0)
        else:
            print(
                "README.md is out-of-date. Run generate_readme.py without --check to update.",
                file=sys.stderr,
            )
            sys.exit(1)

    readme_path.write_text(new_readme, encoding="utf-8")
    print(f"Generated {readme_path}")


def generate_json(papers, json_path):
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(
        json.dumps({"papers": papers}, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Generated {json_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Generate README.md and papers.json from papers.yaml"
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check if README is up-to-date (exit 1 if not)",
    )
    parser.add_argument(
        "--skip-json", action="store_true", help="Skip generating papers.json"
    )
    args = parser.parse_args()

    base = Path(__file__).parent.parent
    papers_yaml = base / "papers.yaml"
    readme_path = base / "README.md"
    json_path = base / "docs" / "papers.json"

    if not papers_yaml.exists():
        print(f"ERROR: {papers_yaml} not found", file=sys.stderr)
        sys.exit(1)

    papers = load_papers(papers_yaml)

    generate_readme(papers, readme_path, check_mode=args.check)

    if not args.check and not args.skip_json:
        generate_json(papers, json_path)


if __name__ == "__main__":
    main()
