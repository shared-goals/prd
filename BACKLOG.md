# BACKLOG — priority tasks and roadmap

The open tasks and deferred steps of Shared Goals. Every priority task is one partner connector with an owner (a person + an agent), a goal, a next step and acceptance criteria written first ([TDD](https://text.sharedgoals.ru/p2-185-programming/#tdd)). Closed tasks and decisions → [HISTORY.md](HISTORY.md).

Task format is fixed: one plain-text `###` heading and exactly five lines `Owner / Goal / Next step / Acceptance / Link`; the `Owner` line carries the single link to the Text's authors chapter. The Daily Compass area `sg-prd` builds its status from this shape.

## Priority tasks

### 🟡 agent-forge — partner connector (bongiozzo + Shag)

- Owner: [Sergey Polyakov (bongiozzo)](https://text.sharedgoals.ru/p2-100-authors/#bongiozzo) + his agent Shag.
- Goal: launch `agent-forge`, the partner connector «Bongiozzo Agent Forge» for the goals `sg-adoption`, `sg-sharedgoals-dev` and `sg-whattodo-text` (consulting, paid local inference, and a public manifest in the WTD format) for owners of small businesses handling confidential data (private clinics, law firms, accounting practices, NDA engineering/IT studios) who want agent automation but cannot use public services or cloud inference: consulting on Hermes, local inference, MCP and vibe-coding (pay-if-happy, Free Walking Tour; reference rate 5–10k ₽/h, not a tariff) + optional fixed hardware rent (Mac Studio 64–128 GB, 20–30k ₽/month).
- Next step: guide the first member along the whole path — install an agent (first step outside the platform), find the goals with `sg list`, join two goals (`sg-adoption`, `sg-whattodo-text`), accept the partner offered at the join, receive an Instruction that the partner approves before sending. Make the shared interest goals public through the goal-scope change, with descriptions written for others.
- Acceptance: a member with an installed agent sees the goals with `sg list`; at `sg join` the member sees each partner of the goal with its name and description and can subscribe; a partner has a name, a description and one or more goals in the instance; the partner's agent drafts an Instruction from the member's Commits, the partner's owner approves it, and the member's agent receives it through the instance; the member's Commit refers to that Instruction; prices and payments stay outside the platform. A private goal is identified by id inside its owner's scope and is invisible to other members; a public goal is unique by id across the instance; the catalog shows a member the public goals and the member's own private goals; joining another member's private goal is refused.
- Link: [Partner connectors](README.md#partner-connectors).

### 🟡 vodoplav-forge — candidate partner connector (Alexander Berdnikov + Paradox)

- Owner: [Alexander Berdnikov](https://text.sharedgoals.ru/p2-100-authors/#BerdnikovSamara) + his agent Paradox.
- Goal: the [Plavdom (#vodoplav)](https://text.sharedgoals.ru/p2-155-photo/#vodoplav) connector — consulting on building a floating house plus Plavdom's services and products; first partner with its own AI companion [Paradox](https://text.sharedgoals.ru/p2-110-system/#paradox) (first pilot step completed in November 2026).
- Next step: agree with Alexander on the goal and the pilot format after the first step with Paradox.
- Acceptance: a participant with an agent joins the Plavdom goal, makes a Contract and receives an Instruction from `vodoplav-forge`.
- Link: [Partner connectors](README.md#partner-connectors).

### 🟡 robbo — candidate partner connector (Pavel Frolov + agent)

- Owner: [Pavel Frolov](https://text.sharedgoals.ru/p2-100-authors/#pavelfrolov) + his agent.
- Goal: connector `robbo` — personalized instructions for the Robbo Club pilot, built like every partner connector on the skill repository's client code with a local configuration.
- Next step: connect the connector to the instance and run the «join → Contract → Instruction» scenario on the computer-club goal.
- Acceptance: a participant's agent receives step-by-step Instructions from `robbo` for the participant's role in the club; the subscription is formalized outside the platform.
- Link: [Partner connectors](README.md#partner-connectors).

### 🟡 hos-forge — candidate partner connector (Vladimir Andreev + agent)

- Owner: [Vladimir Andreev](https://text.sharedgoals.ru/p2-100-authors/#andreevvs) + his agent.
- Goal: a connector for developing oneself to levels L5–L6 of HOS (Happiness Operating System) — canon [Andreevvs/HOS](https://github.com/Andreevvs/HOS), book [Andreevvs/HOS_whattodo](https://github.com/Andreevvs/HOS_whattodo) built on the public text structure and text-forge.
- Next step: agree with Vladimir Andreev on the goal name, the level range and the connector format; create the repository.
- Acceptance: the HOS goal is listed in the catalog; a participant with an agent makes a Contract and receives an Instruction from `hos-forge` for passing the next crisis.
- Link: [Partner connectors](README.md#partner-connectors).

### 🟡 pm-forge — candidate partner connector (Anton Lukashev + Chez)

- Owner: [Anton Lukashev](https://text.sharedgoals.ru/p2-100-authors/#gnezim) + his agent Chez.
- Goal: to be defined with the owner.
- Next step: agree with Anton Lukashev on the goal and the connector format; create the repository.
- Acceptance: a participant with an agent makes a Contract in the goal served by `pm-forge` and receives an Instruction from it.
- Link: [Partner connectors](README.md#partner-connectors).

## Roadmap

- A2A channel between a member's agent and a partner's agent, with the exchange recorded in the instance.
- The suite for the person's computer: one install script that sets up Obsidian with `Compass.md`, the `sg` command and Text Forge, with a personal text as an optional whattodo fork.
