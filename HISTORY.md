# HISTORY — short log

Decisions and facts as a dated list. A link points to the commit where the decision was made: in the Text ([bongiozzo/whattodo](https://github.com/bongiozzo/whattodo)) or in this repository. Open tasks → [BACKLOG.md](BACKLOG.md).

## 2026

- **2026-12-22** — Goal scope: a private goal is identified by id inside its owner's scope, a public goal is unique by id across the instance; five shared-interest goals went public with descriptions written from the owner's Commits. [PRD 6f9db4a](https://github.com/shared-goals/prd/commit/6f9db4a)
- **2026-12-19** — Partner connectors (`agent-forge`, `robbo` and the candidates) share one implementation: the skill repository's client code bound to the official platform API, with each partner's configuration, prompts and enhancements kept locally; no separate repository per connector; the `shared-goals/robbo` repository is archived. The instance is REST-only and the MCP server runs on the agent's host.
- **2026-12-18** — Planning the `agent-forge` flow: goal `sg-adoption` «Adopt Shared Goals» replaces `sg-private-agent`; the sphere belongs to the Contract (one per Contract, a member's own perception); [Instruction](https://text.sharedgoals.ru/p2-180-sharedgoals/#entity_instruction) and Subscription are stored in the instance, formed on the partner's side; the MCP server runs on the agent's machine inside the `shared-goals` skill and the instance serves REST only.
- **2026-12-16** — PRD repository refactor: whole repo in English; README opens with the Text and its main-idea summary, merges entities into one concepts section, separates Agent (Hermes), Skill, MCP and Markdown/Obsidian vaults with Text links, and moves concrete partner details to BACKLOG; BACKLOG holds only the five priority partner-connector tasks (person + agent); `ACCEPTANCE.md` removed; `AGENTS.md` and `make check` added.
- **2026-12-15** — Partner connectors `agent-forge`, `vodoplav-forge`, `robbo`; the Companion works in two contexts (Public/Manifest, Private/Internal); README in one screen; `IMPLEMENTATION.md` removed.
- **2026-12-05** — The goal catalog requires an agent key; the public-only filter sits behind the key. [PRD 8d3b0e7](https://github.com/shared-goals/prd/commit/8d3b0e7) · [instance 9d0a823](https://github.com/shared-goals/instance/commit/9d0a823)
- **2026-12-03** — One canonical «Shared Goals Repository Map» block in every repository. [PRD c885870](https://github.com/shared-goals/prd/commit/c885870)
- **2026-08-25** — Repository map validation script. [PRD 0b46377](https://github.com/shared-goals/prd/commit/0b46377)
- **2026-07-19** — `Compass.md` becomes the MVP planning base: agent-facing `/compass/next-steps`, `#sg-*` tags, user approval before create/update/delete. [PRD 12795d1](https://github.com/shared-goals/prd/commit/12795d1)
- **2026-07-18** — Implementation contract and repository map; Hindsight as the development coordination layer; acceptance-first development; platform anti-goals. [PRD ed26426](https://github.com/shared-goals/prd/commit/ed26426) · [PRD b8ac3d1](https://github.com/shared-goals/prd/commit/b8ac3d1)
- **2026-04-22** — Agent-first architecture: messenger bots removed from scope. [PRD 5d5abc9](https://github.com/shared-goals/prd/commit/5d5abc9) · Text [34ad5c4](https://github.com/bongiozzo/whattodo/commit/34ad5c4)
- **2026-04-21** — First partner candidate: Plavdom (#vodoplav). [PRD 103e491](https://github.com/shared-goals/prd/commit/103e491)
- **2026-04-20** — Goal Discovery moved to post-MVP; Harness Engineering named as the positioning of Shared Goals. [PRD 124525f](https://github.com/shared-goals/prd/commit/124525f) · Text [2363124](https://github.com/bongiozzo/whattodo/commit/2363124)
- **2026-04-18** — Open Heart as the principle of sales and product design; convergence of meanings through the skills of faith. Text [d41c690](https://github.com/bongiozzo/whattodo/commit/d41c690)
- **2026-04-15** — Shared prayer as a precedent of social accountability. Text [726a4ae](https://github.com/bongiozzo/whattodo/commit/726a4ae)
- **2026-04-10** — AI singularity definition clarified. Text [17a7b94](https://github.com/bongiozzo/whattodo/commit/17a7b94)
- **2026-04-06** — Repositories section (instance, robbo). [PRD 311d53f](https://github.com/shared-goals/prd/commit/311d53f)
- **2026-04-05** — Fighting addictions: a vow is a Contract using all four skills. Text [8dcdc4f](https://github.com/bongiozzo/whattodo/commit/8dcdc4f)
- **2026-04-04** — Surrogates of the four psychologies; the Jung quote on faith and knowledge; attribute inheritance of a goal left open. Text [2f92e6e](https://github.com/bongiozzo/whattodo/commit/2f92e6e) · [87ce006](https://github.com/bongiozzo/whattodo/commit/87ce006)
- **2026-04-02** — The MVP partner defines the target group; the goal creator does not moderate commits (goal criteria + organic moderation); the Action Plan is in MVP; repository split into README/BACKLOG/HISTORY/RESEARCH. [PRD e877e93](https://github.com/shared-goals/prd/commit/e877e93) · [bb3d57e](https://github.com/shared-goals/prd/commit/bb3d57e) · [29192b3](https://github.com/shared-goals/prd/commit/29192b3) · Text [94e12c0](https://github.com/bongiozzo/whattodo/commit/94e12c0) · [c53f1d2](https://github.com/bongiozzo/whattodo/commit/c53f1d2)
- **2026-03-12** — One MVP persona; the key metric is execution of solo vs group contracts with a ≥15% threshold. [PRD 8aa5f7f](https://github.com/shared-goals/prd/commit/8aa5f7f)
- **2026-03-07** — Initial PRD and data model specification. [PRD 205cbbd](https://github.com/shared-goals/prd/commit/205cbbd)

## Early closed decisions (March 2026)

Fixed in daily commits of March–April 2026; no stable permalink.

- **Anonymity:** a commit is not public by default; aggregates are anonymous; no personal ratings.
- **Roles:** no roles in the MVP — all participants are equal.
- **Scale:** SQLite up to ~10k commits, then PostgreSQL.
- **Analogues:** no direct ones; StickK and Beeminder are the nearest, with monetary penalties.
- **Addictions persona:** a vow is a Contract; moved to RESEARCH as an illustration.
- **Obsidian integration:** belongs to text-forge, not to the platform.
- **Activity UX:** show freshness («someone invested X minutes this week») separately from the participant counter.
- **Cold start:** replaced by «the MVP partner defines the target group».
- **Agent skill:** the repository `shared-goals/skill` exists; the protocol is the platform API.
- **Positioning towards the state:** an independent civic tool complementing national goals from below; `instance_id` in Goal prepares future instances.
- **`instance_id`:** `instance_id: str = "default"`; `instance_id + goal_id` is the global goal identifier.
- **Faith:** Faith is the fourth skill, equal to Will, Mind and Feelings; `skill_tag = faith`.
- **Telegram bot (aiogram):** chosen, then cancelled by the agent-first architecture.
