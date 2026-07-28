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

##### Navigation

- [2026/03] Understanding the Use of a Large Language Model-Powered Guide to Make Virtual Reality Accessible for Blind and Low Vision People. [[paper](https://arxiv.org/abs/2603.09964)]

##### Dialogue

- [2026/04] Evaluating Scene-based In-Situ Item Labeling for Immersive Conversational Recommendation. [[paper](https://arxiv.org/abs/2604.09698)]
- [2026/03] Design Space and Implementation of RAG-Based Avatars for Virtual Archaeology. [[paper](https://arxiv.org/abs/2603.23353)]
- [2025/12] Exploring User Acceptance and Concerns toward LLM-powered Conversational Agents in Immersive Extended Reality. [[paper](https://arxiv.org/abs/2512.15343)]
- [2025/08] Behavioral and Symbolic Fillers as Delay Mitigation for Embodied Conversational Agents in Virtual Reality. [[paper](https://arxiv.org/abs/2508.11781)]
- [2025/07] Mitigating Response Delays in Free-Form Conversations with LLM-powered Intelligent Virtual Agents. [[paper](https://arxiv.org/abs/2507.22352)]
- [2025/05] Exploring LLM-Powered Role and Action-Switching Pedagogical Agents for History Education in Virtual Reality. [[paper](https://arxiv.org/abs/2505.02699)]
- [2025/04] Bridging Industrial Expertise and XR with LLM-Powered Conversational Agents. [[paper](https://arxiv.org/abs/2504.05527)]
- [2025/03] Designing VR Simulation System for Clinical Communication Training with LLMs-Based Embodied Conversational Agents. [[paper](https://arxiv.org/abs/2503.01767)]
- [2024/12] Takeaways from Applying LLM Capabilities to Multiple Conversational Avatars in a VR Pilot Study. [[paper](https://arxiv.org/abs/2501.00168)]
- [2024/11] CUIfy the XR: An Open-Source Package to Embed LLM-powered Conversational Agents in XR. [[paper](https://arxiv.org/abs/2411.04671)]
- [2024/10] ELLMA-T: an Embodied LLM-agent for Supporting English Language Learning in Social VR. [[paper](https://arxiv.org/abs/2410.02406)]
- [2024/03] LLM-Powered Virtual Reality NPCs: A Study on Real-Time Conversational Agents in Immersive Environments. [[paper](https://arxiv.org/abs/2403.08540)]

##### Social

- [2026/03] Reading the Mood Behind Words: Integrating Prosody-Derived Emotional Context into Socially Responsive VR Agents. [[paper](https://arxiv.org/abs/2603.09324)]
- [2026/03] Dynamic Multimodal Expression Generation for LLM-Driven Pedagogical Agents: From User Experience Perspective. [[paper](https://arxiv.org/abs/2603.09536)]
- [2025/09] What if Virtual Agents Had Scents? Users' Judgments of Virtual Agent Personality and Appeals in Encounters. [[paper](https://arxiv.org/abs/2509.11342)]
- [2025/08] How LLMs are Shaping the Future of Virtual Reality. [[paper](https://arxiv.org/abs/2508.00737)]
- [2025/08] I Can't Join, But I Will Send My Agent: Stand-in Enhanced Asynchronous Meetings (SEAM). [[paper](https://arxiv.org/abs/2508.17676)]
- [2025/07] An Empirical Evaluation of AI-Powered Non-Player Characters' Perceived Realism and Performance in Virtual Reality Environments. [[paper](https://arxiv.org/abs/2507.10469)]
- [2025/07] Evaluating Social Acceptance of eXtended Reality (XR) Agent Technology: A User Study (Extended Version). [[paper](https://arxiv.org/abs/2507.16562)]
- [2025/02] Integrating Personality into Digital Humans: A Review of LLM-Driven Approaches for Virtual Reality. [[paper](https://arxiv.org/abs/2503.16457)]
- [2025/02] The Impact of Navigation on Proxemics in an Immersive VE with Conversational Agents. [[paper](https://arxiv.org/abs/2502.20990)]
- [2024/11] The influence of persona and conversational task on social interactions with a LLM-controlled embodied conversational agent. [[paper](https://arxiv.org/abs/2411.05653)]
- [2024/09] Safe Guard: an LLM-agent for Real-time Voice-based Hate Speech Detection in Social Virtual Reality. [[paper](https://arxiv.org/abs/2409.15623)]

##### Generative

- [2025/12] Evaluation of Generative Models for Emotional 3D Animation Generation in VR. [[paper](https://arxiv.org/abs/2512.16081)]
- [2025/10] GenLARP: Enabling Immersive Live Action Role-Play through LLM-Generated Worlds and Characters. [[paper](https://arxiv.org/abs/2510.14277)]
- [2025/10] Storycaster: An AI System for Immersive Room-Based Storytelling. [[paper](https://arxiv.org/abs/2510.22857)]

#### Game Engine

##### Dialogue

- [2025/10] Deflanderization for Game Dialogue: Balancing Character Authenticity with Task Execution in LLM-based NPCs. [[paper](https://arxiv.org/abs/2510.13586)]
- [2024/10] MCPDial: A Minecraft Persona-driven Dialogue Dataset. [[paper](https://arxiv.org/abs/2410.21627)]
- [2024/04] LLM+Unity: Integration of Large Language Models into Unity Game Engine for NPC Dialogue. [[paper](https://arxiv.org/abs/2404.02833)]
- [2024/02] LLM-based NPCs: Language Models for Non-Player Characters in Games. [[paper](https://arxiv.org/abs/2402.00865)]
- [2024/01] Humanoid Agent: Exploring Finite State Machine and Large Language Model for NPCs. [[paper](https://arxiv.org/abs/2401.03250)]
- [2024/01] ChatGPT for Games: Leveraging Large Language Models for Game Design and NPC Interaction. [[paper](https://arxiv.org/abs/2401.01844)]

##### Social

- [2026/06] Fog of Love: Engineering Virtuous Agent Behavior with Affinity-based Reinforcement Learning in a Game Environment. [[paper](https://arxiv.org/abs/2606.04750)]
- [2026/05] One Policy, Infinite NPCs: Persona-Traceable Shared RL Policies for Scalable Game Agents. [[paper](https://arxiv.org/abs/2605.23652)]
- [2025/10] Combining Reinforcement Learning and Behavior Trees for NPCs in Video Games with AMD Schola. [[paper](https://arxiv.org/abs/2510.14154)]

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

- [2024/10] Simulating User Agents for Embodied Conversational-AI. [[paper](https://arxiv.org/abs/2410.23535)]
- [2024/09] MM-Conv: A Multi-modal Conversational Dataset for Virtual Humans. [[paper](https://arxiv.org/abs/2410.00253)]
- [2023/11] Role-Playing Agents: Learning from the Social Mind. [[paper](https://arxiv.org/abs/2311.01081)]
- [2023/10] Conviction: A Dataset of Character Beliefs for Believable Dialogue. [[paper](https://arxiv.org/abs/2310.00103)]

##### Social

- [2025/09] Learning to Generate Pointing Gestures in Situated Embodied Conversational Agents. [[paper](https://arxiv.org/abs/2509.12507)]
- [2025/02] Static Vs. Agentic Game Master AI for Facilitating Solo Role-Playing Experiences. [[paper](https://arxiv.org/abs/2502.19519)]
- [2024/12] CharacterBox: Evaluating the Role-Playing Capabilities of LLMs in Text-Based Virtual Worlds. [[paper](https://arxiv.org/abs/2412.05631)]
- [2024/08] Drama Engine: A Framework for Narrative Agents. [[paper](https://arxiv.org/abs/2408.11574)]
- [2024/08] Open Role-Playing with Delta-Engines. [[paper](https://arxiv.org/abs/2408.05842)]
- [2024/03] Social Simulation: Large Language Models as NPCs in Social Dilemmas. [[paper](https://arxiv.org/abs/2403.01205)]
- [2024/03] AI Town: An Open-Source Sandbox for Building LLM-Powered Virtual Towns. [[paper](https://arxiv.org/abs/2403.01411)] [[code](https://github.com/a16z-infra/ai-town)]
- [2023/04] Generative Agents: Interactive Simulacra of Human Behavior. [[paper](https://arxiv.org/abs/2304.03442)]
- [2023/03] CAMEL: Communicative Agents for Mind Exploration of Large Language Model Society. [[paper](https://arxiv.org/abs/2303.17760)] [[code](https://github.com/camel-ai/camel)]

##### Generative

- [2026/06] IVIE: A Neuro-symbolic Approach to Incremental and Validated Generation of Interactive Fiction Worlds. [[paper](https://arxiv.org/abs/2606.13348)]
- [2026/04] From World-Gen to Quest-Line: A Dependency-Driven Prompt Pipeline for Coherent RPG Generation. [[paper](https://arxiv.org/abs/2604.25482)]
- [2025/07] Grounded Gesture Generation: Language, Motion, and Space. [[paper](https://arxiv.org/abs/2507.04522)]
- [2025/07] Behave Your Motion: Habit-preserved Cross-category Animal Motion Transfer. [[paper](https://arxiv.org/abs/2507.07394)]
- [2025/05] AsynFusion: Towards Asynchronous Latent Consistency Models for Decoupled Whole-Body Audio-Driven Avatars. [[paper](https://arxiv.org/abs/2505.15058)]

#### Mixed Reality

##### Social

- [2026/05] Deco: Extending Personal Physical Objects into Pervasive AI Companion through a Dual-Embodiment Framework. [[paper](https://arxiv.org/abs/2605.03882)]
- [2026/04] UNSEEN: A Cross-Stack LLM Unlearning Defense against AR-LLM Social Engineering Attacks. [[paper](https://arxiv.org/abs/2604.23141)]
- [2026/04] PhySE: A Psychological Framework for Real-Time AR-LLM Social Engineering Attacks. [[paper](https://arxiv.org/abs/2604.23148)]
- [2025/08] Livia: An Emotion-Aware AR Companion Powered by Modular AI Agents and Progressive Memory Compression. [[paper](https://arxiv.org/abs/2509.05298)]
- [2025/05] SEAR: A Multimodal Dataset for Analyzing AR-LLM-Driven Social Engineering Behaviors. [[paper](https://arxiv.org/abs/2505.24458)]
- [2025/04] On the Feasibility of Using MultiModal LLMs to Execute AR Social Engineering Attacks. [[paper](https://arxiv.org/abs/2504.13209)]
- [2024/12] SocialMind: LLM-based Proactive AR Social Assistive System with Human-like Perception for In-situ Live Interactions. [[paper](https://arxiv.org/abs/2412.04036)]

### Embodied Agents

#### VR / XR

##### Perception

- [2026/02] SIAgent: Spatial Interaction Agent via LLM-powered Eye-Hand Motion Intent Understanding in VR. [[paper](https://arxiv.org/abs/2603.00522)]
- [2025/11] Achieving Effective Virtual Reality Interactions via Acoustic Gesture Recognition based on Large Language Models. [[paper](https://arxiv.org/abs/2511.07085)]
- [2025/10] ComboBench: Can LLMs Manipulate Physical Devices to Play Virtual Reality Games?. [[paper](https://arxiv.org/abs/2510.24706)]
- [2025/08] Large Language Models as Visualization Agents for Immersive Binary Reverse Engineering. [[paper](https://arxiv.org/abs/2508.13413)]
- [2025/02] AIvaluateXR: An Evaluation Framework for on-Device AI in XR with Benchmarking Results. [[paper](https://arxiv.org/abs/2502.15761)]
- [2024/04] Spatial Intelligence for VR Agents: Scene Graph Generation and Reasoning. [[paper](https://arxiv.org/abs/2404.05811)]

##### Navigation

- [2026/07] VRExplorer: A Model-based Approach for Semi-Automated Testing of Virtual Reality Scenes. [[paper](https://arxiv.org/abs/2607.10174)]
- [2025/09] VRScout: Towards Real-Time, Autonomous Testing of Virtual Reality Games. [[paper](https://arxiv.org/abs/2511.00002)]
- [2025/08] Navigation Pixie: Implementation and Empirical Study Toward On-demand Navigation Agents in Commercial Metaverse. [[paper](https://arxiv.org/abs/2508.03216)]
- [2025/04] Exploring Context-aware and LLM-driven Locomotion for Immersive Virtual Reality. [[paper](https://arxiv.org/abs/2504.17331)]

##### Dialogue

- [2025/04] RAG-VR: Leveraging Retrieval-Augmented Generation for 3D Question Answering in VR Environments. [[paper](https://arxiv.org/abs/2504.08256)]

##### Generative

- [2026/07] CoGen3D: An Agentic Human-AI Co-Design Pipeline for 3D Asset Generation for Virtual Reality. [[paper](https://arxiv.org/abs/2607.03731)]
- [2026/02] Robo-Saber: Generating and Simulating Virtual Reality Players. [[paper](https://arxiv.org/abs/2602.18319)]
- [2026/01] HCVR Scene Generation: High Compatibility Virtual Reality Environment Generation for Extended Redirected Walking. [[paper](https://arxiv.org/abs/2601.14679)]
- [2025/09] XR Blocks: Accelerating Human-centered AI + XR Innovation. [[paper](https://arxiv.org/abs/2509.25504)]
- [2025/02] LLMER: Crafting Interactive Extended Reality Worlds with JSON Data Generated by Large Language Models. [[paper](https://arxiv.org/abs/2502.02441)]
- [2025/01] See What I Imagine, Imagine What I See: Human-AI Co-Creation System for 360 Panoramic Video Generation in VR. [[paper](https://arxiv.org/abs/2501.15456)]
- [2025/01] MetaDecorator: Generating Immersive Virtual Tours through Multimodality. [[paper](https://arxiv.org/abs/2501.16164)]

##### Planning

- [2026/07] Beyond Conversations: Spatially-Anchored Previews for Intent Disambiguation in LLM-Assisted Geometry Editing in Virtual Reality. [[paper](https://arxiv.org/abs/2607.23201)]
- [2026/03] Self++: Co-Determined Agency for Human--AI Symbiosis in Extended Reality. [[paper](https://arxiv.org/abs/2603.28306)]
- [2025/04] Tell-XR: Conversational End-User Development of XR Automations. [[paper](https://arxiv.org/abs/2504.09104)]
- [2025/02] Can You Move These Over There? An LLM-based VR Mover for Supporting Object Manipulation. [[paper](https://arxiv.org/abs/2502.02201)]
- [2024/06] Human-AI Collaboration in VR: Shared Autonomy for Teleoperation. [[paper](https://arxiv.org/abs/2406.05102)]

#### Game Engine

##### Perception

- [2026/06] OmniGameArena: A Unified UE5 Benchmark for VLM Game Agents with Improvement Dynamics. [[paper](https://arxiv.org/abs/2606.09826)]
- [2026/03] GameplayQA: A Benchmarking Framework for Decision-Dense POV-Synced Multi-Video Understanding of 3D Virtual Agents. [[paper](https://arxiv.org/abs/2603.24329)]
- [2025/06] VoyagerVision: Investigating the Role of Multi-modal Information for Open-ended Learning Systems. [[paper](https://arxiv.org/abs/2507.00079)]
- [2025/05] PLAICraft: Large-Scale Time-Aligned Vision-Speech-Action Dataset for Embodied AI. [[paper](https://arxiv.org/abs/2505.12707)]
- [2025/03] JARVIS-VLA: Post-Training Large-Scale Vision Language Models to Play Visual Games with Keyboards and Mouse. [[paper](https://arxiv.org/abs/2503.16365)]
- [2024/12] UnrealZoo: Enriching Photo-realistic Virtual Worlds for Embodied AI. [[paper](https://arxiv.org/abs/2412.20977)]

##### Dialogue

- [2025/01] BAP v2: An Enhanced Task Framework for Instruction Following in Minecraft Dialogues. [[paper](https://arxiv.org/abs/2501.10836)]

##### Social

- [2024/11] MindForge: Empowering Embodied Agents with Theory of Mind for Lifelong Cultural Learning. [[paper](https://arxiv.org/abs/2411.12977)]

##### Generative

- [2026/04] Cutscene Agent: An LLM Agent Framework for Automated 3D Cutscene Generation. [[paper](https://arxiv.org/abs/2604.25318)]
- [2026/01] High-quality generation of dynamic game content via small language models. [[paper](https://arxiv.org/abs/2601.23206)]
- [2025/10] Procedural Game Level Design with Deep Reinforcement Learning. [[paper](https://arxiv.org/abs/2510.15120)]
- [2025/09] 90% Faster, 100% Code-Free: MLLM-Driven Zero-Code 3D Game Development. [[paper](https://arxiv.org/abs/2509.26161)]
- [2025/09] Automated Unity Game Template Generation from GDDs via NLP and Multi-Modal LLMs. [[paper](https://arxiv.org/abs/2509.08847)]
- [2024/10] DreamGarden: A Designer Assistant for Growing Games from a Single Prompt. [[paper](https://arxiv.org/abs/2410.01791)]
- [2024/08] Diffusion Models Are Real-Time Game Engines. [[paper](https://arxiv.org/abs/2408.14837)]
- [2024/08] Game Development as Human-LLM Interaction. [[paper](https://arxiv.org/abs/2408.09386)]

##### Planning

- [2026/05] PEAM: Parametric Embodied Agent Memory through Contrastive Internalization of Experience in Minecraft. [[paper](https://arxiv.org/abs/2605.27762)]
- [2026/04] Experience Transfer for Multimodal LLM Agents in Minecraft Game. [[paper](https://arxiv.org/abs/2604.05533)]
- [2025/12] Synergizing Code Coverage and Gameplay Intent: Coverage-Aware Game Playtesting with LLM-Guided RL. [[paper](https://arxiv.org/abs/2512.12706)]
- [2025/11] Knowledge Graph-enhanced LLM for Incremental Game PlayTesting. [[paper](https://arxiv.org/abs/2511.02534)]
- [2025/09] OpenHA: A Series of Open-Source Hierarchical Agentic Models in Minecraft. [[paper](https://arxiv.org/abs/2509.13347)]
- [2025/08] CrafterDojo: A Suite of Foundation Models for Building Open-Ended Embodied Agents in Crafter. [[paper](https://arxiv.org/abs/2508.13530)]
- [2025/08] VistaWise: Building Cost-Effective Agent with Cross-Modal Knowledge Graph for Minecraft. [[paper](https://arxiv.org/abs/2508.18722)]
- [2025/06] Optimus-3: Dual-Router Aligned Mixture-of-Experts Agent with Dual-Granularity Reasoning-Aware Policy Optimization. [[paper](https://arxiv.org/abs/2506.10357)]
- [2025/03] Agents in the Sandbox: End-to-End Crash Bug Reproduction for Minecraft. [[paper](https://arxiv.org/abs/2503.20036)]
- [2025/02] Optimus-2: Multimodal Minecraft Agent with Goal-Observation-Action Conditioned Policy. [[paper](https://arxiv.org/abs/2502.19902)]
- [2024/12] MineStudio: A Streamlined Package for Minecraft AI Agent Development. [[paper](https://arxiv.org/abs/2412.18293)]
- [2024/10] ADAM: An Embodied Causal Agent in Open-World Environments. [[paper](https://arxiv.org/abs/2410.22194)]
- [2024/08] Optimus-1: Hybrid Multimodal Memory Empowered Agents Excel in Long-Horizon Tasks. [[paper](https://arxiv.org/abs/2408.03615)]

#### Simulated

##### Perception

- [2026/07] SPEAR: A Simulator for Photorealistic Embodied AI Research. [[paper](https://arxiv.org/abs/2607.06701)]
- [2026/06] Look-Before-Move: Narrative-Grounded World Visual Attention in Dynamic 3D Story Worlds. [[paper](https://arxiv.org/abs/2606.26964)]
- [2026/05] GROW: Aligning GRPO with State-Action Modeling for Open-World VLM Agents. [[paper](https://arxiv.org/abs/2605.20246)]
- [2025/09] Boosting Embodied AI Agents through Perception-Generation Disaggregation and Asynchronous Pipeline Execution. [[paper](https://arxiv.org/abs/2509.09560)]
- [2025/04] How to Enable LLM with 3D Capacity? A Survey of Spatial Reasoning in LLM. [[paper](https://arxiv.org/abs/2504.05786)]
- [2025/02] EmbodiedBench: Comprehensive Benchmarking Multi-modal Large Language Models for Vision-Driven Embodied Agents. [[paper](https://arxiv.org/abs/2502.09560)]
- [2024/10] ROCKET-1: Mastering Open-World Interaction with Visual-Temporal Context Prompting. [[paper](https://arxiv.org/abs/2410.17856)]
- [2023/10] Embodied AI: A Survey on Learning, Reasoning and Planning for embodied agents. [[paper](https://arxiv.org/abs/2310.02531)]
- [2023/07] RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control. [[paper](https://arxiv.org/abs/2307.15818)]
- [2017/12] AI2-THOR: An Interactive 3D Environment for Visual AI. [[paper](https://arxiv.org/abs/1712.05474)] [[code](https://github.com/allenai/ai2thor)]

##### Navigation

- [2025/11] RLSLM: A Hybrid Reinforcement Learning Framework Aligning Rule-Based Social Locomotion Model with Human Social Norms. [[paper](https://arxiv.org/abs/2511.11323)]
- [2024/09] Open-Nav: Exploring Zero-Shot Vision-and-Language Navigation in Continuous Environment with Open-Source LLMs. [[paper](https://arxiv.org/abs/2409.18794)]
- [2021/06] Habitat 2.0: Training Home Assistants to Rearrange their Habitat. [[paper](https://arxiv.org/abs/2106.14405)] [[code](https://github.com/facebookresearch/habitat-lab)]

##### Social

- [2025/11] SimWorld: An Open-ended Realistic Simulator for Autonomous Agents in Physical and Social Worlds. [[paper](https://arxiv.org/abs/2512.01078)]
- [2025/11] FreeAskWorld: An Interactive and Closed-Loop Simulator for Human-Centric Embodied AI. [[paper](https://arxiv.org/abs/2511.13524)]
- [2024/03] Habitat 3.0: A Co-Habitat for Humans, Avatars and Robots. [[paper](https://arxiv.org/abs/2403.17904)] [[code](https://github.com/facebookresearch/habitat-lab)]

##### Generative

- [2026/05] Articraft: An Agentic System for Scalable Articulated 3D Asset Generation. [[paper](https://arxiv.org/abs/2605.15187)]
- [2026/05] SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning. [[paper](https://arxiv.org/abs/2605.09423)]
- [2026/04] SpatialGrammar: A Domain-Specific Language for LLM-Based 3D Indoor Scene Generation. [[paper](https://arxiv.org/abs/2604.27555)]
- [2026/02] PhyScensis: Physics-Augmented LLM Agents for Complex Physical Scene Arrangement. [[paper](https://arxiv.org/abs/2602.14968)]
- [2026/02] SAGE: Scalable Agentic 3D Scene Generation for Embodied AI. [[paper](https://arxiv.org/abs/2602.10116)]
- [2026/02] LLM-Driven 3D Scene Generation of Agricultural Simulation Environments. [[paper](https://arxiv.org/abs/2602.11706)]
- [2026/01] LogicEnvGen: Task-Logic Driven Generation of Diverse Simulated Environments for Embodied AI. [[paper](https://arxiv.org/abs/2601.13556)]
- [2026/01] Wow, wo, val! A Comprehensive Embodied World Model Evaluation Turing Test. [[paper](https://arxiv.org/abs/2601.04137)]
- [2025/11] Yo'City: Personalized and Boundless 3D Realistic City Scene Generation via Self-Critic Expansion. [[paper](https://arxiv.org/abs/2511.18734)]
- [2025/09] SceneWeaver: All-in-One 3D Scene Synthesis with an Extensible and Self-Reflective Agent. [[paper](https://arxiv.org/abs/2509.20414)]
- [2025/09] LatticeWorld: A Multimodal Large Language Model-Empowered Framework for Interactive Complex World Generation. [[paper](https://arxiv.org/abs/2509.05263)]
- [2025/06] Embodied AI Agents: Modeling the World. [[paper](https://arxiv.org/abs/2506.22355)]
- [2025/03] A Generative Approach to High Fidelity 3D Reconstruction from Text Data. [[paper](https://arxiv.org/abs/2503.03664)]
- [2024/12] Text-to-3D Gaussian Splatting with Physics-Grounded Motion Generation. [[paper](https://arxiv.org/abs/2412.05560)]
- [2024/10] EditRoom: LLM-parameterized Graph Diffusion for Composable 3D Room Layout Editing. [[paper](https://arxiv.org/abs/2410.12836)]
- [2022/06] ProcTHOR: Large-Scale Embodied AI Using Procedural Generation. [[paper](https://arxiv.org/abs/2206.06994)]

##### Planning

- [2026/07] SafeRelBench: A Spatial-Relation-Aware Benchmark for Process-Level Safety in VLM-Driven Embodied Agents. [[paper](https://arxiv.org/abs/2607.14543)]
- [2026/06] Automating the Design of Embodied Agent Architectures. [[paper](https://arxiv.org/abs/2606.30111)]
- [2026/03] Safety in Embodied AI: A Survey of Risks, Attacks, and Defenses. [[paper](https://arxiv.org/abs/2605.02900)]
- [2026/01] VirtualEnv: A Platform for Embodied AI Research. [[paper](https://arxiv.org/abs/2601.07553)]
- [2026/01] Structured Self-Consistency: A Multi-Task Evaluation of LLMs on VirtualHome. [[paper](https://arxiv.org/abs/2602.00611)]
- [2025/12] TONGSIM: A General Platform for Simulating Intelligent Machines. [[paper](https://arxiv.org/abs/2512.20206)]
- [2025/10] EmboMatrix: A Scalable Training-Ground for Embodied Decision-Making. [[paper](https://arxiv.org/abs/2510.12072)]
- [2025/10] SENTINEL: A Multi-Level Formal Framework for Safety Evaluation of Foundation Model-based Embodied Agents. [[paper](https://arxiv.org/abs/2510.12985)]
- [2025/09] SafeMind: Benchmarking and Mitigating Safety Risks in Embodied LLM Agents. [[paper](https://arxiv.org/abs/2509.25885)]
- [2025/09] Towards Human Engagement with Realistic AI Combat Pilots. [[paper](https://arxiv.org/abs/2509.26002)]
- [2025/07] LogicGuard: Improving Embodied LLM agents through Temporal Logic based Critics. [[paper](https://arxiv.org/abs/2507.03293)]
- [2025/06] Context Matters! Relaxing Goals with LLMs for Feasible 3D Scene Planning. [[paper](https://arxiv.org/abs/2506.15828)]
- [2025/06] IS-Bench: Evaluating Interactive Safety of VLM-Driven Embodied Agents in Daily Household Tasks. [[paper](https://arxiv.org/abs/2506.16402)]
- [2025/05] Neural Brain: A Neuroscience-inspired Framework for Embodied Agents. [[paper](https://arxiv.org/abs/2505.07634)]
- [2025/04] A Framework for Benchmarking and Aligning Task-Planning Safety in LLM-Based Embodied Agents. [[paper](https://arxiv.org/abs/2504.14650)]
- [2025/03] NeSyC: A Neuro-symbolic Continual Learner For Complex Embodied Tasks In Open Domains. [[paper](https://arxiv.org/abs/2503.00870)]
- [2025/03] Uncertainty in Action: Confidence Elicitation in Embodied Agents. [[paper](https://arxiv.org/abs/2503.10628)]
- [2025/02] Towards Robust and Secure Embodied AI: A Survey on Vulnerabilities and Attacks. [[paper](https://arxiv.org/abs/2502.13175)]
- [2025/01] MINDSTORES: Memory-Informed Neural Decision Synthesis for Task-Oriented Reinforcement in Embodied Systems. [[paper](https://arxiv.org/abs/2501.19318)]
- [2024/12] TANGO: Training-free Embodied AI Agents for Open-world Tasks. [[paper](https://arxiv.org/abs/2412.10402)]
- [2024/10] Embodied Agent Interface: Benchmarking LLMs for Embodied Decision Making. [[paper](https://arxiv.org/abs/2410.07166)]
- [2024/09] Spatial Reasoning and Planning for Deep Embodied Agents. [[paper](https://arxiv.org/abs/2409.19479)]
- [2024/09] KARMA: Augmenting Embodied AI Agents with Long-and-short Term Memory Systems. [[paper](https://arxiv.org/abs/2409.14908)]
- [2024/09] Embodied-RAG: General Non-parametric Embodied Memory for Retrieval and Generation. [[paper](https://arxiv.org/abs/2409.18313)]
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

- [2025/11] Words into World: A Task-Adaptive Agent for Language-Guided Spatial Retrieval in AR. [[paper](https://arxiv.org/abs/2512.00294)]
- [2025/11] Teaching LLMs to See and Guide: Context-Aware Real-Time Assistance in Augmented Reality. [[paper](https://arxiv.org/abs/2511.00730)]
- [2025/10] LabOS: The AI-XR Co-Scientist That Sees and Works With Humans. [[paper](https://arxiv.org/abs/2510.14861)]
- [2025/09] Sensible Agent: A Framework for Unobtrusive Interaction with Proactive AR Agents. [[paper](https://arxiv.org/abs/2509.09255)]
- [2024/12] Everyday AR through AI-in-the-Loop. [[paper](https://arxiv.org/abs/2412.12681)]
- [2024/05] Embodied AI in Mixed Reality: Spatial Understanding with Vision-Language Models. [[paper](https://arxiv.org/abs/2405.07133)]

##### Navigation

- [2025/08] An Embodied AR Navigation Agent: Integrating BIM with Retrieval-Augmented Generation for Language Guidance. [[paper](https://arxiv.org/abs/2508.16602)]

##### Social

- [2025/12] PILAR: Personalizing Augmented Reality Interactions with LLM-based Human-Centric and Trustworthy Explanations for Daily Use Cases. [[paper](https://arxiv.org/abs/2512.17172)]

##### Generative

- [2025/03] From Voices to Worlds: Developing an AI-Powered Framework for 3D Object Generation in Augmented Reality. [[paper](https://arxiv.org/abs/2503.16474)]
- [2025/02] Generative AI Framework for 3D Object Generation in Augmented Reality. [[paper](https://arxiv.org/abs/2502.15869)]

##### Planning

- [2025/08] Designing Memory-Augmented AR Agents for Spatiotemporal Reasoning in Personalized Task Assistance. [[paper](https://arxiv.org/abs/2508.08774)]
- [2025/01] YETI (YET to Intervene) Proactive Interventions by Multimodal AI Agents in Augmented Reality Tasks. [[paper](https://arxiv.org/abs/2501.09355)]
- [2024/12] ARChef: An iOS-Based Augmented Reality Cooking Assistant Powered by Multimodal Gemini LLM. [[paper](https://arxiv.org/abs/2412.00627)]
- [2024/10] Satori: Towards Proactive AR Assistant with Belief-Desire-Intention User Modeling. [[paper](https://arxiv.org/abs/2410.16668)]

### Planning Agents

#### Game Engine

##### Generative

- [2024/12] Oasis: The First Open-World AI Video Game. [[paper](https://arxiv.org/abs/2412.17790)]
- [2024/05] DIAMOND: Diffusion World Model for Reinforcement Learning. [[paper](https://arxiv.org/abs/2405.12399)] [[code](https://github.com/ucd-dream/diamond)]
- [2024/02] Genie: Generative Interactive Environments. [[paper](https://arxiv.org/abs/2402.15391)]
- [2023/11] Genie 2: A Large-Scale Foundation Model for Interactive Environments. [[paper](https://arxiv.org/abs/2312.14148)]
- [2023/01] DreamerV3: Mastering Diverse Domains through World Models. [[paper](https://arxiv.org/abs/2301.04104)] [[code](https://github.com/danijar/dreamer)]

##### Planning

- [2025/05] Experience-based Knowledge Correction for Robust Planning in Minecraft. [[paper](https://arxiv.org/abs/2505.24157)]
- [2025/05] MineAnyBuild: Benchmarking Spatial Planning for Open-world AI Agents. [[paper](https://arxiv.org/abs/2505.20148)]
- [2024/12] Plancraft: an evaluation dataset for planning with LLM agents. [[paper](https://arxiv.org/abs/2412.21033)]
- [2024/11] APT: Architectural Planning and Text-to-Blueprint Construction Using Large Language Models for Open-World Agents. [[paper](https://arxiv.org/abs/2411.17255)]
- [2024/04] IRIS: Autonomous 3D-Agent Interactions in Minecraft. [[paper](https://arxiv.org/abs/2404.01977)]

#### Simulated

##### Generative

- [2024/05] World Models for Embodied Agents: A Survey. [[paper](https://arxiv.org/abs/2405.03204)]

##### Planning

- [2026/04] AgenticCache: Cache-Driven Asynchronous Planning for Embodied AI Agents. [[paper](https://arxiv.org/abs/2604.24039)]
- [2026/03] AsgardBench -- Evaluating Visually Grounded Interactive Planning Under Minimal Feedback. [[paper](https://arxiv.org/abs/2603.15888)]
- [2025/09] Training Agents Inside of Scalable World Models. [[paper](https://arxiv.org/abs/2509.24527)]
- [2025/09] Plan Verification for LLM-Based Embodied Task Completion Agents. [[paper](https://arxiv.org/abs/2509.02761)]
- [2025/04] WALL-E 2.0: World Alignment by NeuroSymbolic Learning improves World Model-based LLM Agents. [[paper](https://arxiv.org/abs/2504.15785)]
- [2024/12] SafeAgentBench: A Benchmark for Safe Task Planning of Embodied LLM Agents. [[paper](https://arxiv.org/abs/2412.13178)]
- [2024/10] WALL-E: World Alignment by Rule Learning Improves World Model-based LLM Agents. [[paper](https://arxiv.org/abs/2410.07484)]

### Multi-Agent Systems

#### Game Engine

##### Social

- [2025/03] Enabling Rapid Shared Human-AI Mental Model Alignment via the After-Action Review. [[paper](https://arxiv.org/abs/2503.19607)]

##### Generative

- [2026/07] AI Native Games: A Survey and Roadmap. [[paper](https://arxiv.org/abs/2607.00527)]
- [2025/08] Multi-Agent Game Generation and Evaluation via Audio-Visual Recordings. [[paper](https://arxiv.org/abs/2508.00632)]
- [2025/02] Amorphous Fortress Online: Collaboratively Designing Open-Ended Multi-Agent AI and Game Environments. [[paper](https://arxiv.org/abs/2502.05632)]

##### Planning

- [2026/06] Multi-agent Framework for Time-Sensitive Complementary Collaboration in Minecraft. [[paper](https://arxiv.org/abs/2606.15684)]
- [2026/06] Agentic Knowledge Tracing: A Multi-Agent LLM Architecture for Stealth Assessment of Financial Literacy in Serious Games. [[paper](https://arxiv.org/abs/2606.25358)]
- [2026/02] RuleSmith: Multi-Agent LLMs for Automated Game Balancing. [[paper](https://arxiv.org/abs/2602.06232)]
- [2025/09] A Data-Driven Discretized CS:GO Simulation Environment to Facilitate Strategic Multi-Agent Planning Research. [[paper](https://arxiv.org/abs/2509.06355)]
- [2025/08] CausalMACE: Causality Empowered Multi-Agents in Minecraft Cooperative Tasks. [[paper](https://arxiv.org/abs/2508.18797)]
- [2025/03] Unreal-MAP: Unreal-Engine-Based General Platform for Multi-Agent Reinforcement Learning. [[paper](https://arxiv.org/abs/2503.15947)]
- [2025/03] Parallelized Planning-Acting for Efficient LLM-based Multi-Agent Systems in Minecraft. [[paper](https://arxiv.org/abs/2503.03505)]
- [2025/01] HIVEX: A High-Impact Environment Suite for Multi-Agent Research (extended version). [[paper](https://arxiv.org/abs/2501.04180)]
- [2024/12] TeamCraft: A Benchmark for Multi-Modal Multi-Agent Systems in Minecraft. [[paper](https://arxiv.org/abs/2412.05255)]

#### Simulated

##### Perception

- [2026/02] MA3DSG: Multi-Agent 3D Scene Graph Generation for Large-Scale Indoor Environments. [[paper](https://arxiv.org/abs/2602.04152)]
- [2026/01] 3D-Agent: Tri-Modal Multi-Agent Collaboration for Scalable 3D Object Annotation. [[paper](https://arxiv.org/abs/2601.04404)]

##### Navigation

- [2025/09] Advancing Audio-Visual Navigation Through Multi-Agent Collaboration in 3D Environments. [[paper](https://arxiv.org/abs/2509.22698)]

##### Dialogue

- [2024/12] Who Speaks Next? Multi-party AI Discussion Leveraging the Systematics of Turn-taking in Murder Mystery Games. [[paper](https://arxiv.org/abs/2412.04937)]

##### Social

- [2026/06] Orchestrated Reality: From Role-Play to Living, Playable Game Worlds -- LLM-Driven World Simulation as a Parameterized-Action POMDP. [[paper](https://arxiv.org/abs/2606.16014)]
- [2025/06] IndoorWorld: Integrating Physical Task Solving and Social Simulation in A Heterogeneous Multi-Agent Environment. [[paper](https://arxiv.org/abs/2506.12331)]
- [2025/05] BeliefNest: A Joint Action Simulator for Embodied Agents with Theory of Mind. [[paper](https://arxiv.org/abs/2505.12321)]
- [2024/11] Constrained Human-AI Cooperation: An Inclusive Embodied Social Intelligence Challenge. [[paper](https://arxiv.org/abs/2411.01796)]
- [2024/10] Project Sid: Many-agent simulations toward AI civilization. [[paper](https://arxiv.org/abs/2411.00114)]
- [2024/03] Causal Agents: Causal Reasoning in Multi-Agent LLM Systems. [[paper](https://arxiv.org/abs/2403.06163)]
- [2023/08] AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors. [[paper](https://arxiv.org/abs/2308.10848)] [[code](https://github.com/OpenBMB/AgentVerse)]
- [2023/08] AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation. [[paper](https://arxiv.org/abs/2308.08155)] [[code](https://github.com/microsoft/autogen)]
- [2023/08] A Survey on Large Language Model based Autonomous Agents. [[paper](https://arxiv.org/abs/2308.11432)] [[code](https://github.com/Paitesanshi/LLM-Agent-Survey)]

##### Generative

- [2026/06] PhysAgent: Automating Physics-Based 4D Synthesis via Trajectory-Grounded Multi-Agent Feedback. [[paper](https://arxiv.org/abs/2606.08688)]
- [2026/04] PhysCodeBench: Benchmarking Physics-Aware Symbolic Simulation of 3D Scenes via Self-Corrective Multi-Agent Refinement. [[paper](https://arxiv.org/abs/2604.23580)]
- [2025/12] SimWorld-Robotics: Synthesizing Photorealistic and Dynamic Urban Environments for Multimodal Robot Navigation and Collaboration. [[paper](https://arxiv.org/abs/2512.10046)]
- [2025/10] Sketch2BIM: A Multi-Agent Human-AI Collaborative Pipeline to Convert Hand-Drawn Floor Plans to 3D BIM. [[paper](https://arxiv.org/abs/2510.20838)]

##### Planning

- [2026/03] AgentComm-Bench: Stress-Testing Cooperative Embodied AI Under Latency, Packet Loss, and Bandwidth Collapse. [[paper](https://arxiv.org/abs/2603.20285)]
- [2025/11] MADRA: Multi-Agent Debate for Risk-Aware Embodied Planning. [[paper](https://arxiv.org/abs/2511.21460)]
- [2025/06] Language-Driven Coordination and Learning in Multi-Agent Simulation Environments. [[paper](https://arxiv.org/abs/2506.04251)]
- [2025/06] VIKI-R: Coordinating Embodied Multi-Agent Cooperation via Reinforcement Learning. [[paper](https://arxiv.org/abs/2506.09049)]
- [2025/05] Multi-agent Embodied AI: Advances and Future Directions. [[paper](https://arxiv.org/abs/2505.05108)]
- [2025/02] Schema-Guided Scene-Graph Reasoning based on Multi-Agent LLM System. [[paper](https://arxiv.org/abs/2502.03450)]
- [2025/02] Generative Multi-Agent Collaboration in Embodied AI: A Systematic Review. [[paper](https://arxiv.org/abs/2502.11518)]
- [2024/12] Generative Agents for Multi-Agent Autoformalization of Interaction Scenarios. [[paper](https://arxiv.org/abs/2412.08805)]
- [2024/05] Co-LLM-Agents: Collaborative LLM Agents for Game Research. [[paper](https://arxiv.org/abs/2405.09981)]
- [2023/08] MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework. [[paper](https://arxiv.org/abs/2308.00352)] [[code](https://github.com/geekan/MetaGPT)]
- [2023/07] ChatDev: Communicative Agents for Software Development. [[paper](https://arxiv.org/abs/2307.07924)] [[code](https://github.com/OpenBMB/ChatDev)]

#### Mixed Reality

##### Planning

- [2026/01] Beyond Static Instruction: A Multi-agent AI Framework for Adaptive Augmented Reality Robot Training. [[paper](https://arxiv.org/abs/2603.00016)]

<!-- PAPER_LIST_END -->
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
