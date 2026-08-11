#!/usr/bin/env python3
"""Second pass saturation targeting the remaining 7 empty cells.

Uses simpler queries (no cat: prefix to avoid 429), longer delays,
and Semantic Scholar fallback.

Remaining empty cells:
  npc-character / mixed-reality / navigation
  planning-agent / mixed-reality / navigation
  multi-agent / vr-xr / perception
  multi-agent / vr-xr / generative
  multi-agent / vr-xr / planning
  multi-agent / game-engine / perception
  multi-agent / mixed-reality / perception
"""

import re
import sys
import time
from datetime import datetime, timezone, timedelta
from pathlib import Path

import requests
import yaml

ARXIV_ID_PATTERN = re.compile(r"(\d{4}\.\d{4,5})")
ARXIV_SEARCH_API = (
    "http://export.arxiv.org/api/query?search_query={}&start={}&max_results={}"
)
SEMANTIC_SCHOLAR_API = "https://api.semanticscholar.org/graph/v1"

# Phase 1: Simple arXiv queries (no cat:, less likely to 429)
ARXIV_QUERIES = [
    # NPC/MR/Navigation
    (
        '"virtual character" AND "augmented reality" AND navigation',
        "npc-character",
        "mixed-reality",
        "navigation",
        "NPC/MR/Nav",
    ),
    (
        '"avatar" AND "mixed reality" AND (navigation OR wayfinding)',
        "npc-character",
        "mixed-reality",
        "navigation",
        "NPC/MR/Nav v2",
    ),
    # Planning/MR/Navigation
    (
        '("planning agent" OR "task planning") AND ("augmented reality" OR "mixed reality") AND (navigation OR wayfinding)',
        "planning-agent",
        "mixed-reality",
        "navigation",
        "Plan/MR/Nav",
    ),
    (
        '"AR" AND "navigation" AND ("planning" OR "agent")',
        "planning-agent",
        "mixed-reality",
        "navigation",
        "Plan/MR/Nav v2",
    ),
    # Multi-Agent/VR/Perception
    (
        '"virtual reality" AND ("multi-agent" OR "multiagent") AND (perception OR "scene understanding")',
        "multi-agent",
        "vr-xr",
        "perception",
        "MA/VR/Percept",
    ),
    (
        '"VR" AND ("collaborative" OR "multi-user") AND (perception OR awareness)',
        "multi-agent",
        "vr-xr",
        "perception",
        "MA/VR/Percept v2",
    ),
    # Multi-Agent/VR/Generative
    (
        '"virtual reality" AND ("multi-agent" OR "collaborative") AND (generative OR procedural OR "content generation")',
        "multi-agent",
        "vr-xr",
        "generative",
        "MA/VR/Gen",
    ),
    (
        '"social VR" AND (generative OR "world generation" OR "3D content")',
        "multi-agent",
        "vr-xr",
        "generative",
        "MA/VR/Gen v2",
    ),
    # Multi-Agent/VR/Planning
    (
        '"virtual reality" AND ("multi-agent" OR "team") AND (planning OR coordination OR "task allocation")',
        "multi-agent",
        "vr-xr",
        "planning",
        "MA/VR/Plan",
    ),
    (
        '"VR" AND ("multi-agent" OR "collaborative") AND ("decision" OR planning)',
        "multi-agent",
        "vr-xr",
        "planning",
        "MA/VR/Plan v2",
    ),
    # Multi-Agent/Game/Perception
    (
        '"multi-agent" AND (game OR gameplay) AND (perception OR "visual" OR vision)',
        "multi-agent",
        "game-engine",
        "perception",
        "MA/Game/Percept",
    ),
    (
        '"multiplayer" OR "cooperative game" AND ("AI perception" OR "scene understanding")',
        "multi-agent",
        "game-engine",
        "perception",
        "MA/Game/Percept v2",
    ),
    # Multi-Agent/MR/Perception
    (
        '"augmented reality" AND ("multi-agent" OR "multi-user") AND (perception OR sensing)',
        "multi-agent",
        "mixed-reality",
        "perception",
        "MA/MR/Percept",
    ),
    (
        '"mixed reality" AND ("collaborative" OR "shared") AND (perception OR "spatial understanding")',
        "multi-agent",
        "mixed-reality",
        "perception",
        "MA/MR/Percept v2",
    ),
]

SEMANTIC_KEYWORDS = [
    # NPC/MR/Navigation
    "virtual character augmented reality navigation wayfinding",
    "avatar mixed reality navigation guidance",
    # Planning/MR/Navigation
    "task planning augmented reality navigation agent",
    "AR navigation planning agent mixed reality",
    # Multi-Agent/VR/Perception
    "multi-agent virtual reality perception scene understanding",
    "collaborative VR perception multi-user awareness",
    # Multi-Agent/VR/Generative
    "multi-agent virtual reality generative content creation",
    "collaborative VR world generation multi-user",
    # Multi-Agent/VR/Planning
    "multi-agent virtual reality planning coordination",
    "collaborative VR task planning decision making",
    # Multi-Agent/Game/Perception
    "multi-agent game perception visual AI",
    "multiplayer game scene understanding agent",
    # Multi-Agent/MR/Perception
    "multi-agent augmented reality perception spatial",
    "mixed reality multi-user perception collaborative",
]


def classify_paper(title, abstract):
    text = (title + " " + abstract).lower()

    if any(
        k in text
        for k in [
            "multi-agent",
            "multi agent",
            "multiagent",
            "swarm",
            "cooperative agent",
            "team of agents",
            "multi-user",
            "multi user",
        ]
    ):
        agent_type = "multi-agent"
    elif any(
        k in text
        for k in [
            "npc",
            "non-player",
            "non player",
            "virtual character",
            "virtual human",
            "avatar",
            "persona",
            "digital human",
            "conversational agent",
            "game character",
        ]
    ):
        agent_type = "npc-character"
    elif any(
        k in text
        for k in [
            "planning",
            "task planning",
            "goal-oriented",
            "task decomposition",
            "tool use",
            "tool-use",
        ]
    ):
        agent_type = "planning-agent"
    elif any(
        k in text
        for k in ["embodied", "robot", "manipulat", "locomotion", "humanoid", "grasp"]
    ):
        agent_type = "embodied-agent"
    else:
        agent_type = "planning-agent"

    if any(
        k in text
        for k in [
            "augmented reality",
            "mixed reality",
            "spatial computing",
            "hololens",
            "ar headset",
            "apple vision",
        ]
    ):
        environment = "mixed-reality"
    elif any(
        k in text
        for k in [
            "virtual reality",
            " vr ",
            "head-mounted",
            "headset",
            "vrchat",
            "immersive vr",
            "hmd",
        ]
    ):
        environment = "vr-xr"
    elif any(
        k in text
        for k in [
            "unity",
            "unreal",
            "game engine",
            "minecraft",
            "game world",
            "game environment",
            "gameplay",
            "game ai",
            "video game",
            "in-game",
        ]
    ):
        environment = "game-engine"
    elif any(
        k in text
        for k in [
            "simulat",
            "habitat",
            "ai2-thor",
            "maniskill",
            "virtual environment",
            "3d environment",
        ]
    ):
        environment = "simulated"
    elif any(k in text for k in ["xr", "extended reality"]):
        environment = "vr-xr"
    else:
        environment = "simulated"

    if any(
        k in text
        for k in [
            "navigation",
            "path planning",
            "wayfinding",
            "visual navigation",
            "locomotion",
            "route",
        ]
    ):
        capability = "navigation"
    elif any(
        k in text
        for k in [
            "perception",
            "scene understanding",
            "object detection",
            "segmentation",
            "spatial reasoning",
            "visual understanding",
            "recognition",
            "depth estimation",
            "pose estimation",
            "reconstruct",
            "scene graph",
        ]
    ):
        capability = "perception"
    elif any(
        k in text
        for k in [
            "dialogue",
            "conversation",
            "conversational",
            "speech",
            "talk",
            "question answering",
            "qa",
            "chat",
        ]
    ):
        capability = "dialogue"
    elif any(
        k in text
        for k in [
            "social",
            "interaction",
            "cooperation",
            "collaboration",
            "emergent",
            "negotiation",
        ]
    ):
        capability = "social"
    elif any(
        k in text
        for k in [
            "generat",
            "procedural",
            "text-to-3d",
            "synthesis",
            "world model",
            "content generation",
            "scene generation",
            "level design",
            "world building",
            "3d generation",
        ]
    ):
        capability = "generative"
    elif any(
        k in text
        for k in [
            "planning",
            "task",
            "goal",
            "decision",
            "tool use",
            "tool-use",
            "reinforcement learning",
            "policy",
        ]
    ):
        capability = "planning"
    else:
        capability = "planning"

    return agent_type, environment, capability


def is_relevant(title, abstract):
    text = (title + " " + abstract).lower()
    has_env = any(
        k in text
        for k in [
            "virtual reality",
            " vr ",
            "augmented reality",
            " ar ",
            "mixed reality",
            "xr",
            "3d",
            "minecraft",
            "unity",
            "unreal",
            "game engine",
            "game world",
            "embodied",
            "simulat",
            "virtual environment",
            "virtual character",
            "avatar",
            "npc",
            "spatial",
            "immersive",
            "head-mounted",
            "robot",
            "navigation",
        ]
    )
    has_ai = any(
        k in text
        for k in [
            "llm",
            "language model",
            "agent",
            "embodied ai",
            "reinforcement learning",
            "generative",
            "neural",
            "deep learning",
            "foundation model",
            "vision language",
            "vlm",
            "gpt",
            "transformer",
            "multimodal",
        ]
    )
    exclude = any(
        k in text
        for k in [
            "5g",
            "6g",
            "protein",
            "drug discovery",
            "finance",
            "weather",
            "blockchain",
            "medical imaging",
        ]
    )
    return has_env and has_ai and not exclude


def search_arxiv(query, months=60, start=0, max_results=100):
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    cutoff = now - timedelta(days=months * 30)
    date_start = cutoff.strftime("%Y%m%d0000")
    date_end = now.strftime("%Y%m%d") + "2359"
    full_query = f"({query}) AND submittedDate:[{date_start} TO {date_end}]"
    try:
        resp = requests.get(
            ARXIV_SEARCH_API.format(
                requests.utils.quote(full_query), start, max_results
            ),
            timeout=30,
        )
        if resp.status_code == 429:
            print(f" 429, waiting 30s...", flush=True)
            time.sleep(30)
            return search_arxiv(query, months, start, max_results)
        resp.raise_for_status()
        entries = []
        for match in re.finditer(r"<entry>(.*?)</entry>", resp.text, re.DOTALL):
            entry_xml = match.group(1)
            entry = {}
            title_m = re.search(r"<title>(.*?)</title>", entry_xml, re.DOTALL)
            if title_m:
                entry["title"] = re.sub(r"\s+", " ", title_m.group(1).strip())
            id_m = re.search(r"<id>(.*?)</id>", entry_xml)
            if id_m:
                raw_url = id_m.group(1).strip().replace("http://", "https://")
                id_match = ARXIV_ID_PATTERN.search(raw_url)
                if id_match:
                    entry["url"] = f"https://arxiv.org/abs/{id_match.group(1)}"
                else:
                    entry["url"] = raw_url
            published_m = re.search(r"<published>(.*?)</published>", entry_xml)
            if published_m:
                entry["date"] = published_m.group(1).strip()[:7]
            summary_m = re.search(r"<summary>(.*?)</summary>", entry_xml, re.DOTALL)
            if summary_m:
                entry["abstract"] = re.sub(r"\s+", " ", summary_m.group(1).strip())
            if entry.get("title") and entry.get("url"):
                entries.append(entry)
        return entries
    except Exception as e:
        print(f"  WARNING: {e}", flush=True)
        return []


def search_semantic_scholar(keywords, limit=100):
    results = []
    for kw in keywords:
        try:
            resp = requests.get(
                f"{SEMANTIC_SCHOLAR_API}/paper/search",
                params={
                    "query": kw,
                    "limit": limit,
                    "fields": "title,externalIds,abstract,publicationDate",
                    "year": "2022-2026",
                },
                timeout=20,
            )
            if resp.status_code == 200:
                for paper in resp.json().get("data", []):
                    arxiv_ids = paper.get("externalIds", {}).get("ArXiv", None)
                    if arxiv_ids:
                        if isinstance(arxiv_ids, str):
                            arxiv_ids = [arxiv_ids]
                        title = paper.get("title", "")
                        abstract = paper.get("abstract", "") or ""
                        pub_date = paper.get("publicationDate", "") or ""
                        results.append(
                            {
                                "title": title,
                                "url": f"https://arxiv.org/abs/{arxiv_ids[0]}",
                                "date": pub_date[:7] if len(pub_date) >= 7 else "",
                                "abstract": abstract[:500],
                            }
                        )
            time.sleep(1.5)
        except Exception as e:
            print(f"  S2 warning: {e}", flush=True)
    return results


def main():
    yaml_path = Path(__file__).resolve().parent.parent.parent / "papers.yaml"
    with open(yaml_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    papers = data.get("papers", [])

    existing_ids = set()
    existing_titles = set()
    for p in papers:
        m = ARXIV_ID_PATTERN.search(p.get("url", ""))
        if m:
            existing_ids.add(m.group(1))
        existing_titles.add(p.get("title", "").lower().strip())

    print(f"Starting with {len(papers)} papers", flush=True)

    empty_before = set()
    for at in ["npc-character", "embodied-agent", "planning-agent", "multi-agent"]:
        for env in ["vr-xr", "game-engine", "simulated", "mixed-reality"]:
            for cap in [
                "perception",
                "navigation",
                "dialogue",
                "social",
                "generative",
                "planning",
            ]:
                count = sum(
                    1
                    for p in papers
                    if p.get("agent_type") == at
                    and p.get("environment") == env
                    and p.get("capability") == cap
                )
                if count == 0:
                    empty_before.add((at, env, cap))

    print(f"Empty cells: {len(empty_before)}", flush=True)

    all_new = []

    # Phase 1: arXiv with long delays
    print("\n=== PHASE 1: arXiv (simple queries, 8s delay) ===", flush=True)
    for qi, (query, target_at, target_env, target_cap, label) in enumerate(
        ARXIV_QUERIES
    ):
        print(f"  Q{qi + 1}/{len(ARXIV_QUERIES)} [{label}]...", end="", flush=True)
        entries = search_arxiv(query, months=60)
        new_count = 0
        for entry in entries:
            arxiv_id = ARXIV_ID_PATTERN.search(entry.get("url", ""))
            arxiv_id = arxiv_id.group(1) if arxiv_id else None
            if arxiv_id and arxiv_id in existing_ids:
                continue
            if entry.get("title", "").lower().strip() in existing_titles:
                continue
            title = entry.get("title", "")
            abstract = entry.get("abstract", "")
            if not is_relevant(title, abstract):
                continue
            at, env, cap = classify_paper(title, abstract)
            entry["agent_type"] = at
            entry["environment"] = env
            entry["capability"] = cap
            all_new.append(entry)
            if arxiv_id:
                existing_ids.add(arxiv_id)
            existing_titles.add(title.lower().strip())
            new_count += 1
        print(f" {len(entries)} results, {new_count} new", flush=True)
        time.sleep(8)  # Long delay to avoid 429

    # Phase 2: Semantic Scholar
    print("\n=== PHASE 2: Semantic Scholar ===", flush=True)
    s2_results = search_semantic_scholar(SEMANTIC_KEYWORDS, limit=100)
    s2_new = 0
    for entry in s2_results:
        arxiv_id = ARXIV_ID_PATTERN.search(entry.get("url", ""))
        arxiv_id = arxiv_id.group(1) if arxiv_id else None
        if arxiv_id and arxiv_id in existing_ids:
            continue
        if entry.get("title", "").lower().strip() in existing_titles:
            continue
        title = entry.get("title", "")
        abstract = entry.get("abstract", "")
        if not is_relevant(title, abstract):
            continue
        at, env, cap = classify_paper(title, abstract)
        entry["agent_type"] = at
        entry["environment"] = env
        entry["capability"] = cap
        all_new.append(entry)
        if arxiv_id:
            existing_ids.add(arxiv_id)
        existing_titles.add(title.lower().strip())
        s2_new += 1
    print(f"S2 results: {s2_new} new", flush=True)

    # Deduplicate
    seen = set()
    unique_new = []
    for e in all_new:
        if e["url"] not in seen:
            seen.add(e["url"])
            unique_new.append(e)

    print(f"\nTotal new unique: {len(unique_new)}", flush=True)

    # Distribution
    cell_dist = {}
    for e in unique_new:
        key = (e["agent_type"], e["environment"], e["capability"])
        cell_dist[key] = cell_dist.get(key, 0) + 1

    print("\nNew paper distribution:", flush=True)
    for (at, env, cap), count in sorted(cell_dist.items()):
        marker = " <<< TARGET" if (at, env, cap) in empty_before else ""
        print(f"  {at:20s} | {env:15s} | {cap:12s} : {count}{marker}", flush=True)

    # Add to YAML
    for entry in unique_new:
        paper = {
            "title": entry["title"],
            "date": entry.get("date", ""),
            "url": entry["url"],
            "agent_type": entry["agent_type"],
            "environment": entry["environment"],
            "capability": entry["capability"],
            "authors": [],
            "venue": "",
            "code_url": "",
            "project_url": "",
            "abstract": entry.get("abstract", "")[:500],
        }
        papers.append(paper)

    data["papers"] = papers
    with open(yaml_path, "w", encoding="utf-8") as f:
        yaml.dump(
            data, f, default_flow_style=False, allow_unicode=True, sort_keys=False
        )

    # Final stats
    final_cell_counts = {}
    for p in papers:
        key = (
            p.get("agent_type", ""),
            p.get("environment", ""),
            p.get("capability", ""),
        )
        final_cell_counts[key] = final_cell_counts.get(key, 0) + 1

    still_empty = []
    filled = 0
    for at in ["npc-character", "embodied-agent", "planning-agent", "multi-agent"]:
        for env in ["vr-xr", "game-engine", "simulated", "mixed-reality"]:
            for cap in [
                "perception",
                "navigation",
                "dialogue",
                "social",
                "generative",
                "planning",
            ]:
                count = final_cell_counts.get((at, env, cap), 0)
                if count > 0:
                    filled += 1
                else:
                    still_empty.append((at, env, cap))

    print(f"\nDONE: {len(papers)} total papers", flush=True)
    print(f"Filled: {filled}/96 cells", flush=True)
    print(f"Still empty: {len(still_empty)}", flush=True)
    for at, env, cap in still_empty:
        print(f"  EMPTY: {at:20s} | {env:15s} | {cap}", flush=True)


if __name__ == "__main__":
    main()
