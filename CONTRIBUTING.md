# Contributing to Agentic VR Research Paper List

Thank you for your interest in contributing! This guide explains how to add papers to the list.

## Overview

This repository maintains a curated list of papers related to **agentic AI in virtual reality, XR, game engines, and 3D environments**, supporting the living survey [A Living Survey of Agentic AI in Virtual Reality and 3D Environments](https://github.com/tobias-weiss-ai-xr/agentic-vr-research).

The source of truth is `papers.yaml`. The `README.md` is **auto-generated** from `papers.yaml` — never edit it directly.

## Quick Start: Adding a Paper

1. **Check for duplicates** — search `papers.yaml` by title and URL. If the paper already exists, skip.
2. **Edit `papers.yaml`** — add your entry following the schema below.
3. **Validate** — run `python3 scripts/validate_papers.py`
4. **Regenerate README** — run `python3 scripts/generate_readme.py`
5. **Commit and open a PR** — see the PR checklist below.

## papers.yaml Schema

```yaml
papers:
  - title: "Paper Title"                      # Required
    date: "2026-01"                            # Required, YYYY-MM format
    url: "https://arxiv.org/abs/XXXX"          # Required, normalized arXiv URL
    agent_type: "npc-character"                # Required: npc-character | embodied-agent | planning-agent | multi-agent
    environment: "game-engine"                 # Required: vr-xr | game-engine | simulated | mixed-reality
    capability: "dialogue"                     # Required: perception | navigation | dialogue | social | generative | planning
    # Optional fields:
    authors: ["Author1", "Author2"]
    venue: "NeurIPS 2025"
    code_url: "https://github.com/..."
    project_url: "https://..."
    abstract: "..."
    tags: ["tag1", "tag2"]
```

### Field Reference

| Field | Required | Type | Description |
|-------|----------|------|-------------|
| `title` | Yes | string | Full paper title |
| `date` | Yes | string | Publication date in `YYYY-MM` format |
| `url` | Yes | string | Canonical URL (arXiv: `https://arxiv.org/abs/XXXX`) |
| `agent_type` | Yes | string | One of: `npc-character`, `embodied-agent`, `planning-agent`, `multi-agent` |
| `environment` | Yes | string | One of: `vr-xr`, `game-engine`, `simulated`, `mixed-reality` |
| `capability` | Yes | string | One of: `perception`, `navigation`, `dialogue`, `social`, `generative`, `planning` |
| `authors` | No | list\[string\] | Author names, order as on paper |
| `venue` | No | string | Conference/journal name (e.g., "NeurIPS 2025") |
| `code_url` | No | string | Link to code repository |
| `project_url` | No | string | Link to project page |
| `abstract` | No | string | Paper abstract |
| `tags` | No | list\[string\] | Free-form tags (see tag list below) |

## URL Normalization Rules

- **arXiv papers**: always use `https://arxiv.org/abs/XXXX` format
  - Do NOT use `https://doi.org/10.48550/arXiv.XXXX`
  - Do NOT use `https://www.arxiv.org/abs/XXXX`
  - Do NOT use `https://arxiv.org/pdf/XXXX`
  - Do NOT include version suffix (e.g., `v1`, `v2`)
- **Non-arXiv papers**: keep URLs as-is (e.g., `aclanthology.org`, `openreview.net`, `papers.nips.cc`)

## Taxonomy Guide

This repository uses a three-dimensional taxonomy to classify papers. Each paper is assigned one value along each dimension, representing its **primary** contribution.

### Agent Type (who the agent is)

| Agent Type | Description | Examples |
|------------|-------------|----------|
| **npc-character** | AI-driven non-player characters with personality, backstory, or social behavior | Generative NPCs, believable characters, role-playing agents in games |
| **embodied-agent** | Agents that perceive and act within a 3D/virtual body or environment | Embodied AI in simulated homes, robot agents in 3D scenes, VR avatars |
| **planning-agent** | Agents focused on task planning, reasoning, and action selection | Game-playing agents, quest planners, tool-use agents in 3D worlds |
| **multi-agent** | Systems with multiple interacting agents (cooperative or adversarial) | Multi-agent collaboration, emergent social dynamics, agent societies |

### Environment (where the agent operates)

| Environment | Description | Examples |
|-------------|-------------|----------|
| **vr-xr** | Virtual reality, augmented reality, or mixed reality headsets/platforms | Meta Quest apps, AR agents, immersive XR experiences |
| **game-engine** | Game engines and virtual worlds (Unity, Unreal, Minecraft, etc.) | Unity-based agents, Unreal environments, Minecraft agents |
| **simulated** | Academic 3D simulators, physics engines, or synthetic environments | Habitat, AI2-THOR, Isaac Sim, procedurally generated scenes |
| **mixed-reality** | Blends of real and virtual elements, or cross-environment systems | HoloLens agents, virtual production, digital twin agents |

### Capability (what the agent does)

| Capability | Description | Examples |
|-------------|-------------|----------|
| **perception** | Visual/audio/multimodal scene understanding, object detection, spatial reasoning | Scene graph generation, 3D object grounding, spatial awareness |
| **navigation** | Movement, pathfinding, exploration, locomotion in 3D spaces | Visual navigation, waypoint planning, embodied exploration |
| **dialogue** | Natural language interaction, conversation systems, instruction following | NPC dialogue, voice-based control, question answering in 3D |
| **social** | Social interaction, theory of mind, cooperation, crowd behavior | Social NPCs, multi-agent negotiation, emergent social dynamics |
| **generative** | Content generation — levels, assets, animations, narratives, behaviors | Procedural generation, LLM-driven storytelling, animation synthesis |
| **planning** | Task planning, goal decomposition, long-horizon reasoning, tool use | Quest planning, action sequencing, hierarchical task networks |

A paper may span multiple categories. If it does, choose the **primary** contribution for each dimension. The same paper may appear multiple times with different capability values if it makes equally significant contributions.

## Tag List

Tags are optional free-form labels. Common tags include:

| Tag | Use for |
|-----|---------|
| `llm` | Uses large language models as a core component |
| `rl` | Reinforcement learning methods |
| `benchmark` | Introduces a new benchmark or evaluation suite |
| `dataset` | Releases a dataset |
| `survey` | Survey or review paper |
| `open-source` | Code is publicly available |
| `real-time` | Runs in real-time (interactive framerates) |
| `human-study` | Includes human user studies |
| `foundation-model` | Uses or evaluates foundation models (GPT, LLaMA, etc.) |
| `embodiment` | Addresses embodiment, physicality, or body representation |
| `safety` | Addresses safety, alignment, or ethical considerations |
| `transfer` | Sim-to-real transfer or cross-environment generalization |

You may also add custom tags — keep them lowercase and hyphenated.

## Deduplication Checklist

Before adding a paper, check that it is not already in the list:

1. Search `papers.yaml` by **title** (case-insensitive)
2. Search `papers.yaml` by **URL** (normalize arXiv IDs first)
3. If the same paper appears under a different `(agent_type, environment, capability)` triple, that is acceptable — each unique combination is valid
4. Duplicates are detected on the `(title, agent_type, environment, capability)` tuple

## Classification Guidelines

### How to choose Agent Type

- If the paper focuses on **character believability** (personality, emotion, social roles) → `npc-character`
- If the paper focuses on **perception-action loops** in a 3D body → `embodied-agent`
- If the paper focuses on **reasoning, planning, or decision-making** → `planning-agent`
- If the paper focuses on **multi-agent interaction** (2+ agents) → `multi-agent`
- When in doubt, choose the type that best reflects the paper's **primary evaluation target**

### How to choose Environment

- VR/AR/MR headset applications → `vr-xr` or `mixed-reality`
- Unity, Unreal, or game-like virtual worlds → `game-engine`
- Academic simulators (Habitat, AI2-THOR, etc.) → `simulated`
- Cross-environment or hybrid real/virtual → `mixed-reality`
- If a paper uses a game engine as a simulator, prefer `game-engine`

### How to choose Capability

- If the paper's main contribution is about **sensing/understanding** → `perception`
- If the paper's main contribution is about **moving around** → `navigation`
- If the paper's main contribution is about **talking/listening** → `dialogue`
- If the paper's main contribution is about **social dynamics** → `social`
- If the paper's main contribution is about **creating content** → `generative`
- If the paper's main contribution is about **deciding what to do** → `planning`

## Local Development Setup

```bash
pip install -r requirements.txt
```

### Useful Commands

| Command | Description |
|---------|-------------|
| `python3 scripts/validate_papers.py` | Validate `papers.yaml` for errors |
| `python3 scripts/validate_papers.py --fix` | Validate and auto-fix URL normalization |
| `python3 scripts/generate_readme.py` | Regenerate `README.md` from `papers.yaml` |
| `python3 scripts/generate_readme.py --check` | Check if README is up-to-date (CI use) |
| `python3 scripts/fetch/fetch_metadata.py` | Fetch authors/venue/abstract from arXiv and Semantic Scholar |
| `python3 scripts/fetch/fetch_metadata.py --dry-run` | Preview metadata fetches without modifying files |
| `python3 scripts/fetch/fetch_metadata_bulk.py` | Batch-fetch metadata (50 papers per request) |
| `python3 scripts/fetch/fetch_new_papers.py` | Discover new agentic VR papers from arXiv |
| `python3 scripts/fetch/fetch_new_papers.py --dry-run` | Preview new papers without creating anything |
| `python3 scripts/export_bibtex.py` | Export `papers.yaml` to BibTeX |
| `python3 scripts/analysis/generate_analysis.py` | Generate `docs/graph_analysis.html` with interactive charts |

## PR Process

1. Fork this repository
2. Create a branch: `git checkout -b add-paper-name`
3. Edit `papers.yaml` to add your paper entry
4. Run the validator: `python3 scripts/validate_papers.py`
5. Run the README generator: `python3 scripts/generate_readme.py`
6. Commit your changes
7. Open a pull request

## PR Checklist

- [ ] Added entry to `papers.yaml` (not `README.md`)
- [ ] Used normalized URL format (`https://arxiv.org/abs/XXXX`)
- [ ] Checked for duplicates (searched by title and URL)
- [ ] Ran `python3 scripts/validate_papers.py` — no errors
- [ ] Ran `python3 scripts/generate_readme.py` — README updated
- [ ] Used correct date format (YYYY-MM)
- [ ] Assigned all three taxonomy dimensions (`agent_type`, `environment`, `capability`)
