#!/usr/bin/env python3
"""Round 2 saturation: new query angles + Semantic Scholar + citation expansion."""

import json
import random
import re
import sys
import time
import yaml
from datetime import datetime, timezone, timedelta
from pathlib import Path
import requests

ARXIV_ID_PATTERN = re.compile(r"(\d{4}\.\d{4,5})")
ARXIV_SEARCH_API = (
    "http://export.arxiv.org/api/query?search_query={}&start={}&max_results={}"
)
SEMANTIC_SCHOLAR_API = "https://api.semanticscholar.org/graph/v1"
S2_RATE = 1.0

QUERIES_ROUND2 = [
    # New angles not covered in round 1
    'cat:cs.AI AND (abs:"virtual agent" OR abs:"embodied conversational agent") AND (abs:"LLM" OR abs:"language model")',
    'cat:cs.AI AND (abs:"proactive agent" OR abs:"anticipatory") AND (abs:"AR" OR abs:"augmented reality" OR abs:"XR")',
    'cat:cs.AI AND abs:"scene graph" AND (abs:"LLM" OR abs:"language model" OR abs:"agent" OR abs:"VLM") AND abs:"3D"',
    'cat:cs.AI AND abs:"point cloud" AND (abs:"LLM" OR abs:"language model" OR abs:"agent") AND (abs:"understanding" OR abs:"reasoning" OR abs:"3D")',
    'cat:cs.AI AND abs:"open-ended" AND (abs:"game" OR abs:"world" OR abs:"environment") AND (abs:"agent" OR abs:"LLM")',
    'cat:cs.AI AND abs:"world building" AND (abs:"LLM" OR abs:"language model" OR abs:"generative" OR abs"procedural")',
    'cat:cs.CL AND (abs:"spatial" OR abs:"3D") AND abs:"grounding" AND (abs:"language" OR abs:"LLM" OR abs:"VLM")',
    'cat:cs.AI AND abs:"telepresence" AND (abs:"agent" OR abs:"robot" OR abs:"LLM")',
    'cat:cs.AI AND abs:"digital twin" AND (abs:"agent" OR abs:"LLM" OR abs:"virtual") AND abs:"3D"',
    'cat:cs.AI AND abs:"humanoid" AND (abs:"LLM" OR abs:"language model" OR abs:"agent" OR abs:"VLA")',
    'cat:cs.RO AND (abs:"locomotion" OR abs:"manipulation") AND (abs:"LLM" OR abs:"language model" OR abs"VLA" OR abs"vision-language")',
    'cat:cs.AI AND abs:"theory of mind" AND (abs:"agent" OR abs:"embodied" OR abs:"LLM" OR abs"game")',
    'cat:cs.AI AND (abs:"sandbox" OR abs:"playground") AND (abs:"LLM" OR abs:"agent" OR abs"language model") AND abs:"environment"',
    'cat:cs.AI AND abs:" affordance" AND (abs:"LLM" OR abs:"agent" OR abs"VLM") AND (abs:"3D" OR abs"embodied" OR abs"robot")',
    'cat:cs.AI AND abs:"instruction following" AND (abs:"embodied" OR abs:"3D" OR abs"virtual" OR abs"robot") AND (abs:"LLM" OR abs"VLM")',
    'cat:cs.AI AND abs:"visual navigation" AND (abs:"LLM" OR abs:"language model" OR abs"VLM" OR abs"agent")',
    'cat:cs.AI AND abs:"tool use" AND (abs:"embodied" OR abs:"3D" OR abs"virtual" OR abs"game" OR abs"simulated") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"spatial" AND (abs:"reasoning" OR abs:"understanding") AND (abs:"LLM" OR abs"language model") AND (abs:"agent" OR abs"embodied" OR abs"3D" OR abs"VR")',
    'cat:cs.AI AND abs:"task decomposition" AND (abs:"embodied" OR abs:"robot" OR abs"3D" OR abs"virtual") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"human-centered" AND (abs:"AI" OR abs"agent" OR abs"LLM") AND (abs:"VR" OR abs"AR" OR abs"XR" OR abs"immersive")',
    'cat:cs.AI AND abs:"LLM" AND abs:"physics" AND (abs:"3D" OR abs"simulation" OR abs"environment" OR abs"game" OR abs"robot")',
    'cat:cs.AI AND abs:"object detection" AND (abs:"3D" OR abs"VR" OR abs"virtual" OR abs"simulated") AND (abs:"agent" OR abs"LLM")',
    'cat:cs.AI AND abs:"grasping" AND (abs:"LLM" OR abs"VLM" OR abs"VLA" OR abs"language model")',
    'cat:cs.AI AND abs:"semantic" AND abs:"3D" AND (abs:"LLM" OR abs"language model" OR abs"scene")',
    'cat:cs.AI AND abs:"rendering" AND (abs:"LLM" OR abs"generative" OR abs"neural") AND (abs:"3D" OR abs"VR" OR abs"virtual")',
    'cat:cs.AI AND (abs:"rearrangement" OR abs:"tidying" OR abs:"organizing") AND (abs:"embodied" OR abs"robot" OR abs"3D") AND (abs:"LLM" OR abs"agent" OR abs"VLM")',
    'cat:cs.AI AND abs:"activity recognition" AND (abs:"3D" OR abs"virtual" OR abs"embodied" OR abs"simulation") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"common sense" AND (abs:"embodied" OR abs"robot" OR abs"3D" OR abs"virtual") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"rag" AND (abs:"embodied" OR abs"3D" OR abs"VR" OR abs"AR" OR abs"virtual" OR abs"spatial") AND (abs:"agent" OR abs"LLM")',
    'cat:cs.AI AND abs:"gaze" AND (abs:"VR" OR abs"AR" OR abs"virtual" OR abs"immersive") AND (abs:"agent" OR abs"LLM")',
    'cat:cs.AI AND abs:"gesture" AND (abs:"VR" OR abs"AR" OR abs"virtual" OR abs"immersive") AND (abs:"agent" OR abs"LLM")',
    'cat:cs.AI AND abs:"haptic" AND (abs:"VR" OR abs"virtual" OR abs"robot" OR abs"embodied") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"gpt" AND (abs:"robot" OR abs"embodied" OR abs"3D" OR abs"virtual" OR abs"game" OR abs"manipulation")',
    'cat:cs.AI AND abs:"in-context learning" AND (abs:"embodied" OR abs"robot" OR abs"game" OR abs"3D") AND (abs:"agent")',
    'cat:cs.AI AND abs:"transfer learning" AND (abs:"embodied" OR abs"sim-to-real" OR abs"3D") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"reinforcement learning" AND (abs:"LLM" OR abs"language model") AND (abs:"3D" OR abs"game" OR abs"virtual" OR abs"robot")',
    'cat:cs.AI AND abs:"CLIP" AND (abs:"embodied" OR abs"robot" OR abs"3D" OR abs"navigation")',
    'cat:cs.AI AND abs:"open vocabulary" AND (abs:"3D" OR abs"embodied" OR abs"VR" OR abs"AR" OR abs"navigation")',
    'cat:cs.AI AND abs:"egocentric" AND (abs:"LLM" OR abs"VLM" OR abs"agent" OR abs"AR" OR abs"VR")',
    'cat:cs.AI AND abs:"question answering" AND (abs:"3D" OR abs"VR" OR abs"AR" OR abs"virtual" OR abs"spatial") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"bimanual" AND (abs:"LLM" OR abs"VLM" OR abs"VLA" OR abs"agent")',
    'cat:cs.AI AND abs:"mobile manipulator" AND (abs:"LLM" OR abs"VLM" OR abs"VLA" OR abs"language model")',
    'cat:cs.AI AND abs:" tabletop " AND (abs:"LLM" OR abs"VLM" OR abs"agent" OR abs"manipulation" OR abs"robot")',
    'cat:cs.AI AND abs:" kitchen" AND (abs:"LLM" OR abs"VLM" OR abs"agent" OR abs"embodied" OR abs"manipulation")',
    'cat:cs.AI AND abs:"room layout" AND (abs:"LLM" OR abs"language model" OR abs"agent" OR abs"generative")',
    'cat:cs.AI AND abs:"indoor" AND (abs:"navigation" OR abs"exploration") AND (abs:"LLM" OR abs"agent" OR abs"VLM")',
    'cat:cs.AI AND abs:"outdoor" AND (abs:"navigation" OR abs"autonomous") AND (abs:"LLM" OR abs"VLM" OR abs"agent")',
    'cat:cs.AI AND abs:"construction" AND (abs:"3D" OR abs"building") AND (abs:"LLM" OR abs"agent" OR abs"generative")',
    'cat:cs.AI AND abs:"architecture" AND (abs:"3D" OR abs"building") AND (abs:"LLM" OR abs"agent" OR abs"generative")',
    'cat:cs.AI AND abs:"drone" AND (abs:"LLM" OR abs"language model" OR abs"VLM" OR abs"agent") AND (abs:"navigation" OR abs"planning")',
    'cat:cs.AI AND abs:"legged" AND (abs:"LLM" OR abs"VLM" OR abs"agent" OR abs"locomotion")',
    'cat:cs.AI AND abs:" cloth " AND (abs:"LLM" OR abs"VLM" OR abs"agent" OR abs"manipulation" OR abs"simulation")',
    'cat:cs.AI AND abs:"deformable" AND (abs:"LLM" OR abs"VLM" OR abs"agent" OR abs"manipulation" OR abs"robot")',
    'cat:cs.AI AND abs:"articulated" AND (abs:"LLM" OR abs"VLM" OR abs"agent" OR abs"manipulation" OR abs"3D")',
    'cat:cs.AI AND abs:"grasp" AND (abs:"LLM" OR abs"VLM" OR abs"VLA" OR abs"agent")',
    'cat:cs.AI AND abs:"pose estimation" AND (abs:"LLM" OR abs"VLM") AND (abs:"3D" OR abs"VR" OR abs"AR" OR abs"robot")',
    'cat:cs.AI AND abs:"depth estimation" AND (abs:"LLM" OR abs"VLM") AND (abs:"3D" OR abs"VR" OR abs"robot")',
    'cat:cs.AI AND abs:"reconstruction" AND (abs:"3D" OR abs"VR" OR abs"neural rendering") AND (abs:"LLM" OR abs"agent")',
    'cat:cs.AI AND abs:"nerf" AND (abs:"LLM" OR abs"agent" OR abs"VR" OR abs"3D")',
    'cat:cs.AI AND abs:"gaussian splatting" AND (abs:"LLM" OR abs"agent" OR abs"VR" OR abs"3D")',
    'cat:cs.AI AND abs:" physics-based" AND (abs:"agent" OR abs"LLM" OR abs"simulation" OR abs"3D" OR abs"robot")',
]


def classify_paper(title, abstract):
    text = (title + " " + abstract).lower()

    if any(
        k in text
        for k in [
            "multi-agent",
            "multi agent",
            "social simulation",
            "cooperative agent",
            "swarm agent",
        ]
    ):
        if any(
            k in text
            for k in [
                "3d",
                "virtual",
                "game",
                "minecraft",
                "simulated",
                "environment",
                "embodied",
                "robot",
                "navigation",
            ]
        ):
            agent_type = "multi-agent"
        else:
            agent_type = "multi-agent"
    elif any(
        k in text
        for k in [
            "npc",
            "non-player",
            "virtual character",
            "virtual human",
            "avatar",
            "persona",
            "role-play",
            "roleplay",
            "digital human",
            "conversational agent",
            "embodied conversational",
        ]
    ):
        agent_type = "npc-character"
    elif any(
        k in text
        for k in [
            "embodied",
            "robot",
            "manipulat",
            "locomotion",
            "sim-to-real",
            "humanoid",
            "drone",
            "grasp",
            "grasping",
            "mobile manipulator",
            "legged",
            "bimanual",
        ]
    ):
        agent_type = "embodied-agent"
    elif any(
        k in text
        for k in [
            "planning",
            "task",
            "goal",
            "decision",
            "tool use",
            "tool-use",
            "policy",
        ]
    ):
        agent_type = "planning-agent"
    else:
        agent_type = "planning-agent"

    if any(
        k in text
        for k in [
            "virtual reality",
            " vr ",
            "head-mounted",
            "headset",
            "vrchat",
            "immersive vr",
            "vrexplorer",
            "vrsaber",
        ]
    ):
        environment = "vr-xr"
    elif any(
        k in text
        for k in [
            "augmented reality",
            " ar ",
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
            "unity",
            "unreal",
            "game engine",
            "minecraft",
            "game world",
            "game environment",
            "gameplay",
            "game ai",
        ]
    ):
        environment = "game-engine"
    elif any(
        k in text
        for k in [
            "simulated",
            "habitat",
            "ai2-thor",
            "aithor",
            "maniskill",
            "procthor",
            "virtualhome",
            "simulation",
            "3d environment",
            "virtual environment",
            "virtual world",
            "gibson",
            "scanNet",
        ]
    ):
        environment = "simulated"
    elif any(k in text for k in ["xr", "extended reality"]):
        environment = "vr-xr"
    elif any(
        k in text for k in ["real world", "real-world", "physical world", "real robot"]
    ):
        environment = "simulated"
    else:
        environment = "simulated"

    if any(
        k in text
        for k in [
            "navigation",
            "path planning",
            "wayfinding",
            "visual navigation",
            "vlm navigation",
            "visual nav",
        ]
    ):
        capability = "navigation"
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
            "multi-agent",
        ]
    ):
        capability = "social"
    elif any(
        k in text
        for k in [
            "generation",
            "generative",
            "procedural",
            "text-to-3d",
            "text to 3d",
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
            "perception",
            "scene understanding",
            "object detection",
            "segmentation",
            "spatial reasoning",
            "visual understanding",
            "recognition",
            "depth estimation",
            "pose estimation",
            "reconstruction",
            "point cloud",
            "scene graph",
        ]
    ):
        capability = "perception"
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
            "act",
            "grasp",
            "manipulat",
            "rearrangement",
            "instruction follow",
            "common sense",
        ]
    ):
        capability = "planning"
    else:
        capability = "planning"

    tags = []
    if any(k in text for k in ["benchmark", "evaluation", "evaluating"]):
        tags.append("benchmark")
    if "dataset" in text:
        tags.append("dataset")
    if any(k in text for k in ["survey", "review", "overview"]):
        tags.append("survey")
    if any(k in text for k in ["open-source", "open source", "github"]):
        tags.append("open-source")
    if any(k in text for k in ["memory", "remember", "recall", "experience"]):
        tags.append("memory")
    if any(
        k in text for k in ["safety", "attack", "security", "adversarial", "harmful"]
    ):
        tags.append("safety")
    if any(k in text for k in ["real-time", "real time", "latency", "streaming"]):
        tags.append("real-time")

    return agent_type, environment, capability, tags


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
            "virtual world",
            "virtual human",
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
            "procthor",
            "virtualhome",
            "robot",
            "manipulation",
            "navigation",
            "locomotion",
            "humanoid",
            "world model",
            "scene generation",
            "procedural",
            "text-to-3d",
            "teleoperation",
            "sim-to-real",
            "vision language action",
            " vla ",
            "vision-language",
            " vlm ",
            "nerf",
            "gaussian splatting",
            "point cloud",
            "scene graph",
            "grasp",
            "egocentric",
            "depth estimation",
            "pose estimation",
            "reconstruction",
            "game ai",
            "npc",
            "in-game",
            "game agent",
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
            "claude",
            "gemini",
            "llama",
            "vision-language-action",
        ]
    )

    exclude = any(
        k in text
        for k in [
            "6g",
            "5g",
            "ran ",
            "slicing",
            "network slice",
            "sd-ran",
            "wireless",
            "antenna",
            "channel estimation",
            "beamforming",
            "protein",
            "molecular",
            "drug discovery",
            "genomics",
            "finance",
            "stock",
            "trading",
            "portfolio",
            "music generation",
            "audio synthesis",
            "speech synthesis",
            "weather",
            "climate",
            "atmospheric",
            "macroeconomics",
            "cryptocurrency",
            "blockchain",
            "medical imaging",
            "mri",
            "ct scan",
        ]
    )

    return has_env and has_ai and not exclude


def search_arxiv(query, months, start=0, max_results=200):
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
                    "year": "2023-2026",
                },
                timeout=20,
            )
            if resp.status_code == 200:
                for paper in resp.json().get("data", []):
                    arxiv_ids = paper.get("externalIds", {}).get("ArXiv", [])
                    if arxiv_ids:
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
            time.sleep(S2_RATE)
        except Exception as e:
            print(f"  S2 warning: {e}", flush=True)
    return results


def main():
    yaml_path = Path(__file__).resolve().parent.parent / "papers.yaml"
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

    months = 48
    all_new = []

    # Phase 1: New arXiv queries
    print("\n=== PHASE 1: 54 new arXiv queries ===", flush=True)
    for qi, query in enumerate(QUERIES_ROUND2):
        print(f"  Q{qi + 1}/{len(QUERIES_ROUND2)}...", end="", flush=True)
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
            at, env, cap, tags = classify_paper(title, abstract)
            entry["agent_type"] = at
            entry["environment"] = env
            entry["capability"] = cap
            entry["tags"] = tags
            all_new.append(entry)
            if arxiv_id:
                existing_ids.add(arxiv_id)
            existing_titles.add(title.lower().strip())
            new_count += 1
        print(f" {len(entries)} results, {new_count} new", flush=True)
        time.sleep(3)

    print(f"\nPhase 1: {len(all_new)} new papers from arXiv", flush=True)

    # Phase 2: Semantic Scholar
    print("\n=== PHASE 2: Semantic Scholar ===", flush=True)
    s2_keywords = [
        "agentic AI virtual reality",
        "embodied LLM 3D environment",
        "LLM NPC game",
        "multi-agent virtual world simulation",
        "augmented reality AI agent",
        "embodied AI navigation LLM",
        "generative 3D world LLM",
        "spatial reasoning LLM agent",
        "VLM embodied agent manipulation",
        "proactive AR assistant",
        "VR NPC conversational LLM",
        "social simulation LLM game",
        "world model interactive agent",
        "scene graph LLM 3D",
    ]

    s2_results = search_semantic_scholar(s2_keywords, limit=100)
    s2_new = 0
    for entry in s2_results:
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
        at, env, cap, tags = classify_paper(title, abstract)
        entry["agent_type"] = at
        entry["environment"] = env
        entry["capability"] = cap
        entry["tags"] = tags
        all_new.append(entry)
        if arxiv_id:
            existing_ids.add(arxiv_id)
        existing_titles.add(title.lower().strip())
        s2_new += 1

    print(f"Phase 2: {s2_new} new from Semantic Scholar", flush=True)

    # Deduplicate
    seen = set()
    unique_new = []
    for e in all_new:
        if e["url"] not in seen:
            seen.add(e["url"])
            unique_new.append(e)

    print(f"\nTotal new: {len(unique_new)}", flush=True)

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
            "tags": entry.get("tags", []),
        }
        papers.append(paper)

    data["papers"] = papers
    with open(yaml_path, "w", encoding="utf-8") as f:
        yaml.dump(
            data, f, default_flow_style=False, allow_unicode=True, sort_keys=False
        )

    print(f"DONE: {len(papers)} total papers", flush=True)


if __name__ == "__main__":
    main()
