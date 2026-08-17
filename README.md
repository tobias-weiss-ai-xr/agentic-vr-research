<h1 align="center">
  <strong>Agentic VR Research</strong>
</h1>
<h3 align="center">A data-driven survey of Agentic AI in Virtual Reality, XR, and 3D Environments</h3>

<div align="center">
  [![GitHub](https://img.shields.io/badge/GitHub-tobias-weiss-ai-xr/agentic--vr--research-181717.svg?logo=github)](https://github.com/tobias-weiss-ai-xr/agentic-vr-research)
  [![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
  [![CI](https://img.shields.io/github/actions/workflow/status/tobias-weiss-ai-xr/agentic--vr--research/validate.yml?label=CI&logo=github)](https://github.com/tobias-weiss-ai-xr/agentic-vr-research/actions/workflows/validate.yml)
  [![Agent Learning](https://img.shields.io/badge/Agent Learning-agent--learning--research-blue.svg?logo=github)](https://github.com/tobias-weiss-ai-xr/agent-learning-research) [![Agent Memory](https://img.shields.io/badge/Agent Memory-agent--memory--research-b31b1b.svg?logo=github)](https://github.com/tobias-weiss-ai-xr/agent-memory-research) [![Agent Skill](https://img.shields.io/badge/Agent Skill-agent--skill--research-004D40.svg?logo=github)](https://github.com/tobias-weiss-ai-xr/agent-skill-research)
</div>

> 🥽 **Agentic VR research corpus:** agentic AI in virtual reality, extended reality,
> and 3D environments — analyzed with the same taxonomy → momentum → burst → gap
> pipeline as the other `*-research` corpus repos.

<p align="center">
  <img src="https://raw.githubusercontent.com/tobias-weiss-ai-xr/agentic-vr-research/main/assets/visualizations/category_distribution.png" alt="Teaser" width="600" />
</p>

---

## 📋 Table of Contents

- [Introduction](#agentic-vr-research)
- [Taxonomy](#taxonomy)
- [Paper List](#paper-list)
- [Related Projects](#related-projects)
- [Citation](#citation)

## Taxonomy

Papers are classified along three orthogonal dimensions:

| Dimension | Levels |
|-----------|--------|
| **Agent Type** | `npc-character` — LLM NPCs, virtual personas, characters<br>`embodied-agent` — autonomous agents in 3D space<br>`planning-agent` — task/goal-oriented agents<br>`multi-agent` — multi-agent systems, social simulation |
| **Environment** | `vr-xr` — immersive VR/MR headsets<br>`game-engine` — Unity/Unreal simulated worlds<br>`simulated` — AI Habitat, AI2-THOR, ManiSkill<br>`mixed-reality` — AR overlays, spatial computing |
| **Capability** | `perception` — scene understanding, spatial reasoning<br>`navigation` — path planning, locomotion<br>`dialogue` — conversation, emotion, persona<br>`social` — multi-agent interaction, emergent behavior<br>`generative` — world generation, procedural content<br>`planning` — task decomposition, tool use |

## Quick Links

- [CONTRIBUTING.md](CONTRIBUTING.md) — How to add papers
- [scripts/](scripts/) — Validation, generation, and analysis tools
- [docs/graph_analysis.html](docs/graph_analysis.html) — Interactive visualization dashboard

> [!NOTE]
> This list is auto-generated from [papers.yaml](papers.yaml). See [CONTRIBUTING.md](CONTRIBUTING.md) to add papers.

## 📚 Paper List



## 📊 Corpus Statistics

**6,108 papers** across **1 categories**.  
Sources: **arXiv** 5,507 (90%) · **DOI** 498 (8%) · **Other** 103 (1%).  
Full paper list: [GitHub Pages site](https://tobias-weiss-ai-xr.github.io/agentic-vr-research).

### Top categories

| Category | Papers | Recent | |
|----------|--------|--------|-|
|  | **283** | 0 | ████████████ |


### By year

| Year | Papers | |
|------|--------|-|
| 2024 | 1,219 | ███████░░░░░ |
| 2025 | 2,088 | ████████████ |
| 2026 | 1,935 | ███████████░ |


### Momentum (hottest categories)

| Category | Total | Rate | Recent | Score |
|----------|-------|------|--------|-------|
|  | 283 | 23.6/mo | 100% | 100 |


### Trending keywords

| Keyword | Papers | Burst |
|---------|--------|-------|
| opponent | 28 | 1.77 |
| agentic | 228 | 1.76 |
| retrieval | 142 | 1.50 |
| federated | 10 | 1.44 |
| memory | 273 | 1.43 |
| scalable | 198 | 1.43 |
| world model | 244 | 1.38 |
| causal | 80 | 1.37 |


### Top venues

| Venue | Papers |
|-------|--------|
| arXiv (Cornell University) | 22 |
| Lecture notes in computer science | 21 |
| arXiv 2024 | 20 |
| Frontiers in Virtual Reality | 17 |
| MED | 15 |
| Open MIND | 11 |
| IEEE Transactions on Visualization and Computer Graphics | 10 |
| SSRN Electronic Journal | 10 |


### Research gaps (thinnest cells)

| Cell | Papers |
|------|--------|
| `/` | 283 |
| `unknown/unknown` | 5825 |



*Generated 2026-08 by `scripts/standard_stats.py`.*

<!-- PAPER_LIST_END -->

## 🔗 Related Projects

### Similar Surveys & Paper Collections

- **[Awesome Embodied VLA, VA, VLN](https://github.com/jonyzhang2023/awesome-embodied-vla-va-vln)** ⭐ 3,419 — State-of-the-art embodied AI covering Vision-Language-Action models and navigation. Adjacent to memory for spatial/visual contexts in 3D.
- **[Awesome World Models](https://github.com/knightnemo/Awesome-World-Models)** ⭐ 3,242 — World modeling works including generative models and dynamical systems for agents in simulated environments.
- **[Awesome Embodied Robotics and Agent](https://github.com/zchoi/Awesome-Embodied-Robotics-and-Agent)** ⭐ 1,838 — Embodied AI or robots with LLMs: scene understanding, navigation, planning, manipulation.
- **[Awesome LLM Game Agent Papers](https://github.com/git-disl/awesome-LLM-game-agent-papers)** ⭐ 939 — ACM CSUR survey of LLM-based game agents covering NPC AI and game-based benchmarks.
- **[AI Game Dev Tools](https://github.com/Yuan-ManX/ai-game-devtools)** ⭐ 1,283 — AI in game engines (Unity/Unreal): LLMs, world models, 3D generation, animation.
- **[Awesome Game AI](https://github.com/datamllab/awesome-game-ai)** ⭐ 971 — Game AI with focus on multi-agent reinforcement learning.
- **[Awesome Embodied Vision](https://github.com/ChanganVR/awesome-embodied-vision)** ⭐ 704 — Embodied vision research: visual navigation, VLN, visual exploration in 3D.

### Sibling Repositories

- **[Agent Memory Survey](https://github.com/tobias-weiss-ai-xr/agent-memory-research)** — Living survey of 1,047 agent memory papers across a 6-dimension taxonomy.
- **[AMBench](https://github.com/tobias-weiss-ai-xr/agent-memory-bench)** — Unified benchmark for agent memory systems covering all 27 taxonomy cells.
- **[Skill Survey](https://github.com/tobias-weiss-ai-xr/agent-skill-research)** — Living survey of AI agent skills (tool use, planning, reasoning, code generation, etc.)
- **[Skill Bench](https://github.com/tobias-weiss-ai-xr/agent-skill-bench)** — Unified benchmark for evaluating AI agent skills.
- **[Agent Learning Research](https://github.com/tobias-weiss-ai-xr/agent-learning-research)** — Survey of learning in AI agents
- **[Learning Research](https://github.com/tobias-weiss-ai-xr/learning-research)** — Interdisciplinary survey of learning across all disciplines
## 📊 Corpus Statistics

**6,108 papers** across **1 categories**.  
Sources: **arXiv** 5,507 (90%) · **DOI** 498 (8%) · **Other** 103 (1%).  
Full paper list: [GitHub Pages site](https://tobias-weiss-ai-xr.github.io/agentic-vr-research).

### Top categories

| Category | Papers | Recent | |
|----------|--------|--------|-|
|  | **283** | 0 | ████████████ |


### By year

| Year | Papers | |
|------|--------|-|
| 2024 | 1,219 | ███████░░░░░ |
| 2025 | 2,088 | ████████████ |
| 2026 | 1,935 | ███████████░ |


### Momentum (hottest categories)

| Category | Total | Rate | Recent | Score |
|----------|-------|------|--------|-------|
|  | 283 | 23.6/mo | 100% | 100 |


### Trending keywords

| Keyword | Papers | Burst |
|---------|--------|-------|
| opponent | 28 | 1.77 |
| agentic | 228 | 1.76 |
| retrieval | 142 | 1.50 |
| federated | 10 | 1.44 |
| memory | 273 | 1.43 |
| scalable | 198 | 1.43 |
| world model | 244 | 1.38 |
| causal | 80 | 1.37 |


### Top venues

| Venue | Papers |
|-------|--------|
| arXiv (Cornell University) | 22 |
| Lecture notes in computer science | 21 |
| arXiv 2024 | 20 |
| Frontiers in Virtual Reality | 17 |
| MED | 15 |
| Open MIND | 11 |
| IEEE Transactions on Visualization and Computer Graphics | 10 |
| SSRN Electronic Journal | 10 |


### Research gaps (thinnest cells)

| Cell | Papers |
|------|--------|
| `/` | 283 |
| `unknown/unknown` | 5825 |



*Generated 2026-08 by `scripts/standard_stats.py`.*


## 📖 Citation

If you use this work, please cite:

```bibtex
@misc{weiss2026agenticvr,
  author    = {Weiss, Tobias},
  title     = {A Living Survey of Agentic AI in Virtual Reality and 3D Environments},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/tobias-weiss-ai-xr/agentic-vr-research}
}
```
