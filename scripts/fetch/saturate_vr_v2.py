#!/usr/bin/env python3
"""Targeted saturation for empty taxonomy cells in agentic-vr-research.

Empty cells identified (11 total):
  NPC/VR/Perception | NPC/Game/Perception | NPC/MR/(Perception,Navigation,Planning)
  Planning/MR/Navigation
  Multi-Agent/VR/(Perception,Generative,Planning)
  Multi-Agent/Game/Perception | Multi-Agent/MR/Perception

Queries are designed with arXiv API to find papers matching each empty cell.
Results are auto-classified using keyword heuristics.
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

# Each query targets a specific empty cell with arXiv search terms
# Format: (query_string, target_agent_type, target_environment, target_capability, label)
TARGETED_QUERIES = [
    # ── NPC / VR / Perception ──
    (
        'cat:cs.AI AND (abs:"virtual reality" OR abs:"VR" OR abs:"immersive") AND (abs:"npc" OR abs:"non-player" OR abs:"virtual character" OR abs:"digital human") AND (abs:"perception" OR abs:"scene understanding" OR abs:"spatial awareness" OR abs:"object recognition" OR abs:"gaze tracking")',
        "npc-character",
        "vr-xr",
        "perception",
        "NPC/VR/Perception",
    ),
    (
        'cat:cs.HC AND (abs:"virtual reality" OR abs:"VR") AND (abs:"avatar" OR abs:"virtual agent" OR abs:"NPC") AND (abs:"perception" OR abs:"awareness" OR abs:"attention" OR abs:"cognitive load")',
        "npc-character",
        "vr-xr",
        "perception",
        "NPC/VR/Perception v2",
    ),
    # ── NPC / Game Engine / Perception ──
    (
        'cat:cs.AI AND (abs:"game" OR abs:"Unity" OR abs:"Unreal" OR abs:"gameplay") AND (abs:"NPC" OR abs:"non-player character" OR abs:"game character") AND (abs:"perception" OR abs:"sensing" OR abs:"vision" OR abs:"detection" OR abs:"aware")',
        "npc-character",
        "game-engine",
        "perception",
        "NPC/Game/Perception",
    ),
    (
        'cat:cs.AI AND (abs:"game AI" OR abs:"video game" OR abs:"game environment") AND (abs:"character" OR abs:"agent") AND (abs:"perception" OR abs:"visual" OR abs:"sensor")',
        "npc-character",
        "game-engine",
        "perception",
        "NPC/Game/Perception v2",
    ),
    # ── NPC / Mixed Reality / Perception ──
    (
        'cat:cs.AI AND (abs:"augmented reality" OR abs:"mixed reality" OR abs:"AR" OR abs:"spatial computing") AND (abs:"virtual character" OR abs:"avatar" OR abs:"digital human" OR abs:"NPC") AND (abs:"perception" OR abs:"understanding" OR abs:"recognition")',
        "npc-character",
        "mixed-reality",
        "perception",
        "NPC/MR/Perception",
    ),
    # ── NPC / Mixed Reality / Navigation ──
    (
        'cat:cs.AI AND (abs:"augmented reality" OR abs:"mixed reality" OR abs:"AR" OR abs:"spatial computing") AND (abs:"virtual character" OR abs:"guide" OR abs:"avatar") AND (abs:"navigation" OR abs:"wayfinding" OR abs:"path" OR abs:"guidance")',
        "npc-character",
        "mixed-reality",
        "navigation",
        "NPC/MR/Navigation",
    ),
    # ── NPC / Mixed Reality / Planning ──
    (
        'cat:cs.AI AND (abs:"augmented reality" OR abs:"mixed reality" OR abs:"AR" OR abs:"spatial") AND (abs:"virtual agent" OR abs:"assistant" OR abs:"character") AND (abs:"planning" OR abs:"task" OR abs:"goal" OR abs:"decision")',
        "npc-character",
        "mixed-reality",
        "planning",
        "NPC/MR/Planning",
    ),
    # ── Planning Agent / Mixed Reality / Navigation ──
    (
        'cat:cs.AI AND (abs:"augmented reality" OR abs:"mixed reality" OR abs:"AR" OR abs:"spatial computing") AND (abs:"planning" OR abs:"task planning" OR abs:"goal-oriented") AND (abs:"navigation" OR abs:"wayfinding" OR abs:"path planning" OR abs:"route")',
        "planning-agent",
        "mixed-reality",
        "navigation",
        "Planning/MR/Navigation",
    ),
    (
        'cat:cs.RO AND (abs:"augmented reality" OR abs:"AR" OR abs:"mixed reality") AND (abs:"navigation" OR abs:"path planning") AND (abs:"agent" OR abs:"autonomous" OR abs:"robot")',
        "planning-agent",
        "mixed-reality",
        "navigation",
        "Planning/MR/Navigation v2",
    ),
    # ── Multi-Agent / VR / Perception ──
    (
        'cat:cs.AI AND (abs:"virtual reality" OR abs:"VR" OR abs:"immersive") AND (abs:"multi-agent" OR abs:"cooperative" OR abs:"collaborative" OR abs:"team") AND (abs:"perception" OR abs:"sensing" OR abs:"awareness" OR abs:"attention")',
        "multi-agent",
        "vr-xr",
        "perception",
        "MA/VR/Perception",
    ),
    # ── Multi-Agent / VR / Generative ──
    (
        'cat:cs.AI AND (abs:"virtual reality" OR abs:"VR" OR abs:"immersive" OR abs:"social VR") AND (abs:"multi-agent" OR abs:"collaborative" OR abs:"shared") AND (abs:"generative" OR abs:"procedural" OR abs:"world generation" OR abs:"scene generation" OR abs:"3D content")',
        "multi-agent",
        "vr-xr",
        "generative",
        "MA/VR/Generative",
    ),
    # ── Multi-Agent / VR / Planning ──
    (
        'cat:cs.AI AND (abs:"virtual reality" OR abs:"VR" OR abs:"immersive") AND (abs:"multi-agent" OR abs:"multi-robot" OR abs:"team" OR abs:"collaborative") AND (abs:"planning" OR abs:"task allocation" OR abs:"coordination" OR abs:"decision making")',
        "multi-agent",
        "vr-xr",
        "planning",
        "MA/VR/Planning",
    ),
    # ── Multi-Agent / Game Engine / Perception ──
    (
        'cat:cs.AI AND (abs:"game" OR abs:"Unity" OR abs:"Unreal" OR abs:"Minecraft") AND (abs:"multi-agent" OR abs:"multiplayer" OR abs:"cooperative") AND (abs:"perception" OR abs:"vision" OR abs:"sensing" OR abs:"scene understanding")',
        "multi-agent",
        "game-engine",
        "perception",
        "MA/Game/Perception",
    ),
    # ── Multi-Agent / Mixed Reality / Perception ──
    (
        'cat:cs.AI AND (abs:"augmented reality" OR abs:"mixed reality" OR abs:"AR" OR abs:"spatial") AND (abs:"multi-agent" OR abs:"multi-user" OR abs:"collaborative" OR abs:"shared") AND (abs:"perception" OR abs:"sensing" OR abs:"understanding" OR abs:"recognition")',
        "multi-agent",
        "mixed-reality",
        "perception",
        "MA/MR/Perception",
    ),
]

# Fallback simpler queries if the complex ones return few results
FALLBACK_QUERIES = [
    (
        'abs:"npc" AND abs:"perception" AND abs:"virtual"',
        "npc-character",
        "game-engine",
        "perception",
        "NPC/Game/Perception fallback",
    ),
    (
        'abs:"virtual agent" AND abs:"navigation" AND abs:"augmented reality"',
        "npc-character",
        "mixed-reality",
        "navigation",
        "NPC/MR/Nav fallback",
    ),
    (
        'abs:"collaborative" AND abs:"VR" AND abs:"multi-agent" AND abs:"environment"',
        "multi-agent",
        "vr-xr",
        "planning",
        "MA/VR/Planning fallback",
    ),
    (
        'abs:"mixed reality" AND abs:"multi-user" AND abs:"perception"',
        "multi-agent",
        "mixed-reality",
        "perception",
        "MA/MR/Perception fallback",
    ),
    (
        'cat:cs.AI AND (abs:"augmented reality" OR abs:"AR assistant") AND (abs:"planning" OR abs:"task guidance") AND (abs:"navigation" OR abs:"wayfinding")',
        "planning-agent",
        "mixed-reality",
        "navigation",
        "Plan/MR/Nav fallback",
    ),
    (
        'cat:cs.AI AND (abs:"virtual character" OR abs:"avatar") AND (abs:"AR" OR abs:"augmented reality") AND (abs:"planning" OR abs:"goal")',
        "npc-character",
        "mixed-reality",
        "planning",
        "NPC/MR/Plan fallback",
    ),
    (
        'abs:"social VR" AND abs:"generative" AND abs:"content"',
        "multi-agent",
        "vr-xr",
        "generative",
        "MA/VR/Gen fallback",
    ),
    (
        'abs:"game" AND abs:"multi-agent" AND abs:"visual" AND abs:"perception"',
        "multi-agent",
        "game-engine",
        "perception",
        "MA/Game/Percept fallback",
    ),
    (
        'cat:cs.HC AND (abs:"virtual reality" OR abs:"VR") AND (abs:"character" OR abs:"avatar") AND (abs:"perception" OR abs:"recognition" OR abs:"visual")',
        "npc-character",
        "vr-xr",
        "perception",
        "NPC/VR/Percept fallback",
    ),
    (
        'cat:cs.AI AND (abs:"mixed reality" OR abs:"augmented reality") AND (abs:"virtual human" OR abs:"digital human") AND (abs:"perception" OR abs:"scene")',
        "npc-character",
        "mixed-reality",
        "perception",
        "NPC/MR/Percept fallback",
    ),
]


def classify_paper(title, abstract):
    """Auto-classify a paper into the taxonomy based on keyword heuristics."""
    text = (title + " " + abstract).lower()

    # ── Agent Type ──
    if any(
        k in text
        for k in [
            "multi-agent",
            "multi agent",
            "multiagent",
            "swarm",
            "cooperative agent",
            "collaborative ai",
            "team of agents",
            "agent team",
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
            "role-play",
            "roleplay",
            "digital human",
            "conversational agent",
            "embodied conversational",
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
            "task and motion",
            "task & motion",
            "hierarchical task",
        ]
    ):
        agent_type = "planning-agent"
    elif any(
        k in text
        for k in [
            "embodied",
            "robot",
            "manipulat",
            "locomotion",
            "humanoid",
            "grasp",
            "grasping",
        ]
    ):
        agent_type = "embodied-agent"
    else:
        agent_type = "planning-agent"

    # ── Environment ──
    if any(
        k in text
        for k in [
            "augmented reality",
            "mixed reality",
            "spatial computing",
            "hololens",
            "ar headset",
            "ar device",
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

    # ── Capability ──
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
            "point cloud",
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
            "nerf",
            "gaussian",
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
            "instruction follow",
        ]
    ):
        capability = "planning"
    else:
        capability = "planning"

    return agent_type, environment, capability


def is_relevant(title, abstract):
    """Check if a paper is relevant to agentic VR research."""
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
            "extended reality",
            "3d",
            "minecraft",
            "unity",
            "unreal",
            "game engine",
            "game world",
            "gameplay",
            "embodied",
            "simulat",
            "virtual environment",
            "virtual character",
            "avatar",
            "npc",
            "non-player",
            "digital human",
            "spatial",
            "immersive",
            "head-mounted",
            "headset",
            "hololens",
            "metaverse",
            "habitat",
            "ai2-thor",
            "maniskill",
            "robot",
            "manipulation",
            "navigation",
            "locomotion",
            "humanoid",
            "world model",
            "scene generation",
            "procedural",
            "text-to-3d",
            "nerf",
            "gaussian splatting",
            "game ai",
            "in-game",
            "game agent",
            "scene graph",
        ]
    )

    has_ai = any(
        k in text
        for k in [
            "llm",
            "large language model",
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
            "chatgpt",
            "gpt",
            "transformer",
            "multimodal",
            "artificial intelligence",
            "machine learning",
        ]
    )

    exclude = any(
        k in text
        for k in [
            "5g",
            "6g",
            "wireless",
            "antenna",
            "protein",
            "molecular",
            "drug discovery",
            "genomics",
            "finance",
            "stock",
            "trading",
            "music generation",
            "weather",
            "climate",
            "blockchain",
            "medical imaging",
            "mri",
            "ct scan",
            "cryptocurrency",
        ]
    )

    return has_env and has_ai and not exclude


def search_arxiv(query, months=60, start=0, max_results=200):
    """Search arXiv for papers matching a query."""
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

    # Track which empty cells we're targeting
    cell_targets = {}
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
                key = (at, env, cap)
                count = sum(
                    1
                    for p in papers
                    if p.get("agent_type") == at
                    and p.get("environment") == env
                    and p.get("capability") == cap
                )
                cell_targets[key] = count

    empty_before = sum(1 for v in cell_targets.values() if v == 0)
    print(f"Empty cells before: {empty_before}", flush=True)
    for (at, env, cap), count in sorted(cell_targets.items()):
        if count == 0:
            print(f"  EMPTY: {at:20s} | {env:15s} | {cap}", flush=True)

    months = 60
    all_new = []

    # Phase 1: Targeted queries for each empty cell
    print("\n=== PHASE 1: Targeted arXiv queries ===", flush=True)
    all_queries = TARGETED_QUERIES + FALLBACK_QUERIES
    for qi, (query, target_at, target_env, target_cap, label) in enumerate(all_queries):
        print(f"  Q{qi + 1}/{len(all_queries)} [{label}]...", end="", flush=True)
        entries = search_arxiv(query, months)
        new_count = 0
        for entry in entries:
            arxiv_id_match = ARXIV_ID_PATTERN.search(entry.get("url", ""))
            arxiv_id = arxiv_id_match.group(1) if arxiv_id_match else None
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
        time.sleep(3)

    # Phase 2: Broad queries to catch anything missed
    print("\n=== PHASE 2: Broad coverage queries ===", flush=True)
    broad_queries = [
        (
            'cat:cs.AI AND (abs:"virtual character" OR abs:"digital human") AND (abs:"perception" OR abs:"scene" OR abs:"understand")',
            "npc-character",
            "simulated",
            "perception",
            "Broad NPC perception",
        ),
        (
            'cat:cs.AI AND (abs:"AR" OR abs:"augmented reality") AND (abs:"agent" OR abs:"assistant") AND (abs:"planning" OR abs:"task")',
            "planning-agent",
            "mixed-reality",
            "planning",
            "Broad AR planning",
        ),
        (
            'cat:cs.AI AND (abs:"multi-user" OR abs:"shared") AND (abs:"VR" OR abs:"virtual") AND (abs:"AI" OR abs:"agent")',
            "multi-agent",
            "vr-xr",
            "social",
            "Broad shared VR",
        ),
        (
            'cat:cs.AI AND (abs:"multi-agent" OR abs:"multiple agents") AND (abs:"game" OR abs:"gaming") AND (abs:"vision" OR abs:"visual" OR abs:"perception")',
            "multi-agent",
            "game-engine",
            "perception",
            "Broad MA game perception",
        ),
        (
            'cat:cs.AI AND (abs:"mixed reality" OR abs:"spatial computing") AND (abs:"intelligent" OR abs:"AI") AND (abs:"character" OR abs:"guide" OR abs:"assistant")',
            "npc-character",
            "mixed-reality",
            "dialogue",
            "Broad MR NPC",
        ),
    ]
    for qi, (query, target_at, target_env, target_cap, label) in enumerate(
        broad_queries
    ):
        print(f"  B{qi + 1}/{len(broad_queries)} [{label}]...", end="", flush=True)
        entries = search_arxiv(query, months)
        new_count = 0
        for entry in entries:
            arxiv_id_match = ARXIV_ID_PATTERN.search(entry.get("url", ""))
            arxiv_id = arxiv_id_match.group(1) if arxiv_id_match else None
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
        time.sleep(3)

    # Deduplicate
    seen = set()
    unique_new = []
    for e in all_new:
        if e["url"] not in seen:
            seen.add(e["url"])
            unique_new.append(e)

    print(f"\nTotal unique new papers: {len(unique_new)}", flush=True)

    # Print distribution of new papers
    cell_dist = {}
    for e in unique_new:
        key = (e["agent_type"], e["environment"], e["capability"])
        cell_dist[key] = cell_dist.get(key, 0) + 1

    print("\nNew paper distribution:", flush=True)
    for (at, env, cap), count in sorted(cell_dist.items()):
        print(f"  {at:20s} | {env:15s} | {cap:12s} : {count}", flush=True)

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
        key = (p["agent_type"], p["environment"], p["capability"])
        final_cell_counts[key] = final_cell_counts.get(key, 0) + 1

    filled_now = 0
    still_empty = []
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
                    filled_now += 1
                else:
                    still_empty.append((at, env, cap))

    print(f"\nDONE: {len(papers)} total papers", flush=True)
    print(f"Filled: {filled_now}/96 cells", flush=True)
    print(f"Still empty: {len(still_empty)} cells", flush=True)
    for at, env, cap in still_empty:
        print(f"  EMPTY: {at:20s} | {env:15s} | {cap}", flush=True)


if __name__ == "__main__":
    main()
