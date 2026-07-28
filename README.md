<h1 align="center">
  <strong>Agentic VR Research</strong>
</h1>
<h3 align="center">A data-driven survey of Agentic AI in Virtual Reality, XR, and 3D Environments</h3>

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-tobias--weiss--ai--xr/agentic--vr--research-181717.svg?logo=github)](https://github.com/tobias-weiss-ai-xr/agentic-vr-research)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?)](LICENSE)
[![CI](https://img.shields.io/github/actions/workflow/status/tobias-weiss-ai-xr/agentic-vr-research/validate.yml?label=CI&logo=github)](https://github.com/tobias-weiss-ai-xr/agentic-vr-research/actions/workflows/validate.yml)

</div>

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

## 📚 Paper List

<!-- PAPER_LIST_START -->
<!-- PAPER_LIST_START -->

### NPC Characters

#### VR / XR

##### Dialogue

- [2024/03] LLM-Powered Virtual Reality NPCs: A Study on Real-Time Conversational Agents in Immersive Environments. [[paper](https://arxiv.org/abs/2403.08540)]

#### Game Engine

##### Dialogue

- [2024/04] LLM+Unity: Integration of Large Language Models into Unity Game Engine for NPC Dialogue. [[paper](https://arxiv.org/abs/2404.02833)]
- [2024/02] LLM-based NPCs: Language Models for Non-Player Characters in Games. [[paper](https://arxiv.org/abs/2402.00865)]
- [2024/01] Humanoid Agent: Exploring Finite State Machine and Large Language Model for NPCs. [[paper](https://arxiv.org/abs/2401.03250)]
- [2024/01] ChatGPT for Games: Leveraging Large Language Models for Game Design and NPC Interaction. [[paper](https://arxiv.org/abs/2401.01844)]

##### Generative

- [2023/06] STEVE-1: A Generative Model for Text-to-Behavior in Minecraft. [[paper](https://arxiv.org/abs/2306.00937)] [[code](https://github.com/Shalev-Lifshitz/STEVE-1)]

##### Planning

- [2024/05] MindCraft: Collaborative Agents in Minecraft with Human-in-the-Loop. [[paper](https://arxiv.org/abs/2405.12088)] [[code](https://github.com/emergent-mind/mindcraft)]
- [2024/03] A Survey on LLM-based Agents for Games. [[paper](https://arxiv.org/abs/2403.04421)]
- [2023/11] JARVIS-1: Open-World Multi-task Agents with Memory-Augmented Multimodal Language Models. [[paper](https://arxiv.org/abs/2311.05997)]
- [2023/05] Voyager: An Open-Ended Embodied Agent with Large Language Models. [[paper](https://arxiv.org/abs/2305.16291)] [[code](https://github.com/MineDojo/Voyager)]

#### Simulated

##### Navigation

- [2024/02] AgentTrek: Navigating Complex Websites with Large Language Model Agents. [[paper](https://arxiv.org/abs/2402.03029)]

##### Dialogue

- [2023/11] Role-Playing Agents: Learning from the Social Mind. [[paper](https://arxiv.org/abs/2311.01081)]
- [2023/10] Conviction: A Dataset of Character Beliefs for Believable Dialogue. [[paper](https://arxiv.org/abs/2310.00103)]

##### Social

- [2024/03] Social Simulation: Large Language Models as NPCs in Social Dilemmas. [[paper](https://arxiv.org/abs/2403.01205)]
- [2024/03] AI Town: An Open-Source Sandbox for Building LLM-Powered Virtual Towns. [[paper](https://arxiv.org/abs/2403.01411)] [[code](https://github.com/a16z-infra/ai-town)]
- [2023/04] Generative Agents: Interactive Simulacra of Human Behavior. [[paper](https://arxiv.org/abs/2304.03442)]
- [2023/03] CAMEL: Communicative Agents for Mind Exploration of Large Language Model Society. [[paper](https://arxiv.org/abs/2303.17760)] [[code](https://github.com/camel-ai/camel)]

### Embodied Agents

#### VR / XR

##### Perception

- [2024/04] Spatial Intelligence for VR Agents: Scene Graph Generation and Reasoning. [[paper](https://arxiv.org/abs/2404.05811)]

##### Planning

- [2024/06] Human-AI Collaboration in VR: Shared Autonomy for Teleoperation. [[paper](https://arxiv.org/abs/2406.05102)]

#### Simulated

##### Perception

- [2023/10] Embodied AI: A Survey on Learning, Reasoning and Planning for embodied agents. [[paper](https://arxiv.org/abs/2310.02531)]
- [2023/07] RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control. [[paper](https://arxiv.org/abs/2307.15818)]
- [2017/12] AI2-THOR: An Interactive 3D Environment for Visual AI. [[paper](https://arxiv.org/abs/1712.05474)] [[code](https://github.com/allenai/ai2thor)]

##### Navigation

- [2021/06] Habitat 2.0: Training Home Assistants to Rearrange their Habitat. [[paper](https://arxiv.org/abs/2106.14405)] [[code](https://github.com/facebookresearch/habitat-lab)]

##### Social

- [2024/03] Habitat 3.0: A Co-Habitat for Humans, Avatars and Robots. [[paper](https://arxiv.org/abs/2403.17904)] [[code](https://github.com/facebookresearch/habitat-lab)]

##### Generative

- [2022/06] ProcTHOR: Large-Scale Embodied AI Using Procedural Generation. [[paper](https://arxiv.org/abs/2206.06994)]

##### Planning

- [2024/06] RoboCasa: Large-Scale Simulation of Everyday Tasks for Generalist Robots. [[paper](https://arxiv.org/abs/2406.02523)] [[code](https://github.com/robocasa/robocasa)]
- [2024/04] Large Language Models for Robotics: A Survey. [[paper](https://arxiv.org/abs/2404.07247)]
- [2024/04] RoboAgent: Generalization-Capable Robotic Agents with Large Language Models. [[paper](https://arxiv.org/abs/2404.02723)] [[code](https://github.com/roboplanet/roboagent)]
- [2024/03] BEHAVIOR-1K: A Human-Centered Embodied AI Benchmark with 1,000 Everyday Activities. [[paper](https://arxiv.org/abs/2403.09227)]
- [2024/01] OpenSim: A Unified Framework for Sim-to-Real Robotic Manipulation. [[paper](https://arxiv.org/abs/2401.02791)]
- [2023/10] Octo: An Open-Source Generalist Robot Policy. [[paper](https://arxiv.org/abs/2305.08919)] [[code](https://github.com/octo-models/octo)]
- [2023/02] ManiSkill2: A Unified Benchmark for Generalizable Manipulation Skills. [[paper](https://arxiv.org/abs/2302.04659)] [[code](https://github.com/haosulab/ManiSkill2)]
- [2022/04] SayCan: Grounding Language in Robotic Affordances. [[paper](https://arxiv.org/abs/2204.01691)]
- [2018/06] VirtualHome: Simulating Household Activities via Programs. [[paper](https://arxiv.org/abs/1806.07011)] [[code](https://github.com/xavierpuigf/virtualhome)]

#### Mixed Reality

##### Perception

- [2024/05] Embodied AI in Mixed Reality: Spatial Understanding with Vision-Language Models. [[paper](https://arxiv.org/abs/2405.07133)]

### Planning Agents

#### Game Engine

##### Generative

- [2024/12] Oasis: The First Open-World AI Video Game. [[paper](https://arxiv.org/abs/2412.17790)]
- [2024/05] DIAMOND: Diffusion World Model for Reinforcement Learning. [[paper](https://arxiv.org/abs/2405.12399)] [[code](https://github.com/ucd-dream/diamond)]
- [2024/02] Genie: Generative Interactive Environments. [[paper](https://arxiv.org/abs/2402.15391)]
- [2023/11] Genie 2: A Large-Scale Foundation Model for Interactive Environments. [[paper](https://arxiv.org/abs/2312.14148)]
- [2023/01] DreamerV3: Mastering Diverse Domains through World Models. [[paper](https://arxiv.org/abs/2301.04104)] [[code](https://github.com/danijar/dreamer)]

##### Planning

- [2024/04] IRIS: Autonomous 3D-Agent Interactions in Minecraft. [[paper](https://arxiv.org/abs/2404.01977)]

#### Simulated

##### Generative

- [2024/05] World Models for Embodied Agents: A Survey. [[paper](https://arxiv.org/abs/2405.03204)]

### Multi-Agent Systems

#### Simulated

##### Social

- [2024/03] Causal Agents: Causal Reasoning in Multi-Agent LLM Systems. [[paper](https://arxiv.org/abs/2403.06163)]
- [2023/08] AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors. [[paper](https://arxiv.org/abs/2308.10848)] [[code](https://github.com/OpenBMB/AgentVerse)]
- [2023/08] AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation. [[paper](https://arxiv.org/abs/2308.08155)] [[code](https://github.com/microsoft/autogen)]
- [2023/08] A Survey on Large Language Model based Autonomous Agents. [[paper](https://arxiv.org/abs/2308.11432)] [[code](https://github.com/Paitesanshi/LLM-Agent-Survey)]

##### Planning

- [2024/05] Co-LLM-Agents: Collaborative LLM Agents for Game Research. [[paper](https://arxiv.org/abs/2405.09981)]
- [2023/08] MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework. [[paper](https://arxiv.org/abs/2308.00352)] [[code](https://github.com/geekan/MetaGPT)]
- [2023/07] ChatDev: Communicative Agents for Software Development. [[paper](https://arxiv.org/abs/2307.07924)] [[code](https://github.com/OpenBMB/ChatDev)]

<!-- PAPER_LIST_END -->
<!-- PAPER_LIST_END -->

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
