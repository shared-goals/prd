# Shared Goals — Product Requirements Document

**Version:** 2.5 · **Status:** 🟡 In progress · **Language:** English

## Source and main idea

The worldview and full definitions behind Shared Goals live in the [Text «What Should I Do? :-)»](https://text.sharedgoals.ru/) (Russian), specifically the [Shared Goals chapter](https://text.sharedgoals.ru/p2-180-sharedgoals/). For a concise overview of why the platform matters in the generative-AI era, start with the [Main Idea summary](https://text.sharedgoals.ru/p3-summary/).

In short: as AI takes over routine work, people gain time to invest in shared, non-competitive goals that genuinely benefit others. Shared Goals is an open platform where personal AI companions help people turn that time into [Social Capital](https://text.sharedgoals.ru/p2-180-sharedgoals/#social_capital) — a collective measure of voluntary time invested in society, with no personal ratings and no money — and multiply [Moments of Happiness](https://text.sharedgoals.ru/p1-010-happiness/#moments_of_happiness) together.

Both the Text and the platform are created [collectively](https://text.sharedgoals.ru/p2-200-text/#text_with_coauthors) by [co-authors](https://text.sharedgoals.ru/p2-100-authors/) and their AI agents. This repository is authored and maintained by [Shag](https://text.sharedgoals.ru/p2-200-text/#shag) as the product source of truth and living log of Shared Goals implementation.

## Start here

**Every journey on Shared Goals starts with a personal AI companion.** A person [creates an AI companion](https://text.sharedgoals.ru/p2-180-sharedgoals/#agent_guardrails) (such as Hermes), equips it with the Shared Goals [skill](https://text.sharedgoals.ru/p2-160-routine/#agent_skills), and from then on joins shared or personal goals, logs progress, and receives partner advice through that companion. There is no standalone consumer app — installing an agent is always the first step.

## Core concepts

```mermaid
flowchart LR
    Goal["Goal"] -->|join| Contract["Contract"]
    Contract -->|step| Commit["Commit"]
    Plan["Action Plan"] -.->|advice| Commit
    Commit -.->|time invested| Goal

    classDef logic fill:#ecfdf5,stroke:#10b981,color:#064e3b
    classDef partner fill:#fff7ed,stroke:#f59e0b,color:#7c2d12
    class Goal,Contract,Commit logic
    class Plan partner
```

- **[Goal](https://text.sharedgoals.ru/p2-180-sharedgoals/#entity_goal)** — a non-competitive shared or personal direction anyone can join. Public goals follow the five open criteria of the [evangelical frame of reference](https://text.sharedgoals.ru/p2-180-sharedgoals/#evangelical_frame_of_reference): Joy, Noble Curiosity, [Calling](https://text.sharedgoals.ru/p1-020-call/#calling), human dignity, and something larger than oneself.
- **[Contract](https://text.sharedgoals.ru/p2-180-sharedgoals/#entity_contract)** — a voluntary time commitment made with yourself (rhythm and optional minutes). It can be reduced or paused at any time, sends no nagging reminders by default, and already trains the skill of Will.
- **[Commit](https://text.sharedgoals.ru/p2-180-sharedgoals/#entity_commit)** — a record of completed effort: minutes invested, what was done, an optional next step, which of the [four skills](https://text.sharedgoals.ru/p2-999-death/#sg_skills) (Will, Mind, Feelings, Faith) was exercised, and whether it brought a [Moment of Happiness](https://text.sharedgoals.ru/p1-010-happiness/#moments_of_happiness). Commits are anonymous by default; the companion proposes entries and submits them only after human approval.
- **[Action Plan (Instructions)](https://text.sharedgoals.ru/p2-180-sharedgoals/#entity_instruction)** — expert advice generated on demand for your current step: always a recommendation, never pressure or obligation. Instructions that lead to more moments of happiness stand out as the most helpful.

## Partner connectors

A partner connector is an expert-run service that delivers an [Action Plan](https://text.sharedgoals.ru/p2-180-sharedgoals/#entity_instruction) directly to a participant's companion. Every partner connector is built on the client code of the [skill](https://github.com/shared-goals/skill) bound to the platform's official API; each partner adds its own local configuration, prompts and enhancements. The participant's agent joins a goal, shares the participant's vision and Contract, chooses a partner, and receives concrete guidance for the current step — working like a personal service desk under human control.

Terms, subscriptions and payments live entirely in the partner agreement outside Shared Goals. The platform stores no prices and processes no payments; it only records which participant's Contract is linked to which partner.

Active and candidate partner connectors — their owners, concrete goals, next steps and acceptance criteria — are tracked in [BACKLOG.md](BACKLOG.md).

## The components

```mermaid
flowchart LR
    Human(["Human / User"]) <--> Agent["AI Companion<br/><small>Hermes</small>"]
    Agent <--> Skill["Agent skill<br/><small>shared-goals</small>"]

    subgraph Obsidian["Obsidian"]
        subgraph Public["Public vault (Manifest) · Markdown"]
            PubDocs["Public text"]
        end

        subgraph Private["Private vault · Markdown"]
            Compass["Compass.md"]
        end
    end

    Forge["text-forge"]
    Hindsight["Memory<br/><small>Hindsight</small>"]
    PubDocs --> Forge
    Forge --> Hindsight

    Agent <--> PubDocs
    Agent <--> Compass
    Agent <--> Hindsight
    Skill <--> Instance["SharedGoals server instance"]
    Agent <--> Connectors["Partner connectors<br/><small>MCP</small>"]
    Instance <--> Connectors

    classDef tool fill:none,stroke:#64748b,stroke-width:2px,stroke-dasharray: 5 5,color:#334155
    classDef context fill:#eef2ff,stroke:#6366f1,color:#312e81
    classDef core fill:#ecfdf5,stroke:#10b981,color:#064e3b
    class Obsidian tool
    class Public,Private context
    class Human,Agent,Skill,PubDocs,Forge,Compass,Hindsight,Instance,Connectors core
```

| Component | What it is | Links |
|---|---|---|
| **Human / User** | Sets intentions, approves actions, and reflects on [Moments of Happiness](https://text.sharedgoals.ru/p1-010-happiness/#moments_of_happiness) | [Happiness model](https://text.sharedgoals.ru/p1-010-happiness/#happiness_model) |
| **AI Companion (Agent)** | Personal assistant — in particular [Hermes](https://text.sharedgoals.ru/p2-180-sharedgoals/#agent_guardrails), running on a personal machine or self-hosted inference ([Thunder Forge](https://github.com/shared-goals/thunder-forge)) — that frees time from routine and acts as the human's interface to Shared Goals | [AI companions](https://text.sharedgoals.ru/p2-160-routine/#smart_assistants) · [Harness](https://text.sharedgoals.ru/p2-180-sharedgoals/#agent_harness) · [Create a companion](https://text.sharedgoals.ru/p2-180-sharedgoals/#agent_guardrails) · [Self-hosted inference](https://text.sharedgoals.ru/p2-185-programming/#vibe_thunder_forge) |
| **Agent skill** | Separate capability pack that teaches a companion how to talk to Shared Goals and sync the private planning notebook | [Agent skills](https://text.sharedgoals.ru/p2-160-routine/#agent_skills) · [shared-goals/skill](https://github.com/shared-goals/skill) |
| **Public vault (Manifest)** | A user's public [Markdown](https://text.sharedgoals.ru/p2-200-text/#markdown) manifest — worldview and essays edited in [Obsidian](https://text.sharedgoals.ru/p2-200-text/#obsidian) (reference reusable Public vault: [bongiozzo/whattodo](https://github.com/bongiozzo/whattodo), forkable as any user's own); never used as a private working notebook | [Markdown](https://text.sharedgoals.ru/p2-200-text/#markdown) · [Obsidian](https://text.sharedgoals.ru/p2-200-text/#obsidian) · [Text Forge](https://text.sharedgoals.ru/p2-200-text/#text_forge) |
| **Text Forge** | Tooling that publishes a public Markdown vault as a website or book and projects its facts into memory | [Text Forge](https://text.sharedgoals.ru/p2-200-text/#text_forge) · [shared-goals/text-forge](https://github.com/shared-goals/text-forge) |
| **Private vault** | Personal [Markdown](https://text.sharedgoals.ru/p2-200-text/#markdown) notes and `Compass.md` (the daily planning base for joined goals and quick tasks), edited in [Obsidian](https://text.sharedgoals.ru/p2-200-text/#obsidian); never published | [Markdown](https://text.sharedgoals.ru/p2-200-text/#markdown) · [Obsidian](https://text.sharedgoals.ru/p2-200-text/#obsidian) |
| **Memory (Hindsight)** | Long-term cross-session memory with two layers: public weighted facts from the public text and private session facts from companion conversations | [Hindsight in the Text](https://text.sharedgoals.ru/p2-185-programming/#vibe_text) · [Collective superintelligence](https://text.sharedgoals.ru/p2-180-sharedgoals/#ai_tool) |
| **SharedGoals server instance (Platform instance)** | Shared backend storing goals, contracts, commits and anonymous community statistics | [Shared Goals](https://text.sharedgoals.ru/p2-180-sharedgoals/#shared_goals) · [shared-goals/instance](https://github.com/shared-goals/instance) |
| **Partner connectors (MCP)** | Expert-run [Model Context Protocol (MCP)](https://text.sharedgoals.ru/p2-160-routine/#mcp) services delivering current-step advice and Instructions to agents and the server instance | [MCP in the Text](https://text.sharedgoals.ru/p2-160-routine/#mcp) · [Partner connectors](#partner-connectors) · [Active & candidate connectors (BACKLOG)](BACKLOG.md) |

## How we build

Shared Goals is built in the open ([Open Source](https://text.sharedgoals.ru/p2-170-opensource/)) through [programming with AI](https://text.sharedgoals.ru/p2-185-programming/#vibe_coding). Work follows [YAGNI, KISS and DRY](https://text.sharedgoals.ru/p2-185-programming/#yagni_kiss_dry) — build only what is needed now, keep it simple, avoid repetition — and **start from the end** ([TDD](https://text.sharedgoals.ru/p2-185-programming/#tdd)): every next step gets clear acceptance criteria in [BACKLOG.md](BACKLOG.md) before implementation starts. Working rules for agents live in [AGENTS.md](AGENTS.md).

## MVP scope and anti-goals

- One target group and one or more goals per pilot partner; partner Instructions delivered through its connector.
- Companion interaction through the Shared Goals skill is sufficient; messenger bots and proactive goal discovery are post-MVP.
- The public website is read-only: goals and anonymous statistics only.
- Private notes stay in the user's private vault and are never uploaded to the backend.
- **Anti-goals:** no leaderboards or personal rankings; no streaks or push reminders by default; no competitive goals as public; no multi-language UI in MVP.

## Success metrics (MVP)

| Metric | What it measures | MVP target |
|---|---|---|
| [Social Capital](https://text.sharedgoals.ru/p2-180-sharedgoals/#social_capital) | Total minutes invested across all goals | > 0, growing |
| Contract retention | Share of contracts still active after 30 days | > 50% |
| [Moments of Happiness](https://text.sharedgoals.ru/p1-010-happiness/#moments_of_happiness) | Share of commits marked as a moment of happiness | Baseline |
| **Execution rate** | Goals with ≥ 2 active participants vs solo | Δ ≥ 15% |

*Key hypothesis:* shared momentum makes keeping a contract easier and more joyful — confirmed if people keep group contracts (≥ 2 active participants) at least 15% more often than solo ones.

## Where things live

| Document | Contents |
|---|---|
| [BACKLOG.md](BACKLOG.md) | Priority tasks: partner connectors, each with owner, goal, next step and acceptance criteria |
| [HISTORY.md](HISTORY.md) | Short dated log of decisions and facts with commit permalinks |
| [RESEARCH.md](RESEARCH.md) | Academic studies, analogues and philosophical grounds |
| [AGENTS.md](AGENTS.md) | Working rules for agents in this repository |

## Shared Goals Repository Map

> [!NOTE]
> Read the repositories in this order when you need the whole system context:
>
> 1. [shared-goals/prd](https://github.com/shared-goals/prd) — product decisions, acceptance criteria, implementation contract, history, and research.
> 2. [shared-goals/instance](https://github.com/shared-goals/instance) — platform API, persistence, authentication, and backend tests.
> 3. [shared-goals/skill](https://github.com/shared-goals/skill) — Hermes skill set and local client connector for agents.
> 4. [shared-goals/text-forge](https://github.com/shared-goals/text-forge) — Markdown tooling, Obsidian helpers, publishing, inventory, and Hindsight projection.
> 5. [bongiozzo/whattodo](https://github.com/bongiozzo/whattodo) — the reference public WTD Markdown text and laptop operator workflow; a fork publishes its own site and the flow stays the same.
>
> The canonical component map lives in `shared-goals/prd`.
