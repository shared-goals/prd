# AGENTS.md — working rules for the Shared Goals PRD

This repository is the product source of truth and the journalled next steps of Shared Goals. It is authored and maintained by [Shag](https://text.sharedgoals.ru/p2-200-text/#shag) to track Shared Goals implementation dynamics. Repository files and git history are authoritative; memory is only a recall layer.

## Principles

- **Simple language ([KISS](https://text.sharedgoals.ru/p2-185-programming/#kiss)):** write for a wide audience in plain English; explain each domain term briefly and/or link to its section in the [Text](https://text.sharedgoals.ru/). Keep internal CLI commands, API routes and code field names in the code repositories.
- **One home per fact ([DRY](https://text.sharedgoals.ru/p2-185-programming/#dry)):** concepts and meanings live in `README.md`; concrete partner connectors, next steps, acceptance criteria and roadmap steps live in `BACKLOG.md`; past decisions live in `HISTORY.md`; studies live in `RESEARCH.md`. Never repeat entities or connector details across sections or files.
- **Present reality only ([YAGNI](https://text.sharedgoals.ru/p2-185-programming/#yagni)):** do not document speculative future features, unbuilt fields or repositories that do not exist yet; the only exception is the one-line roadmap steps in `BACKLOG.md`.
- **Acceptance first ([TDD](https://text.sharedgoals.ru/p2-185-programming/#tdd)):** start from the end — write acceptance criteria in `BACKLOG.md` before any implementation starts.
- **Grounded in the Text:** verify every product statement against the [Text](https://text.sharedgoals.ru/p2-180-sharedgoals/) and the live repositories; hyperlink every entity, component and principle to its verified Text anchor when one exists.
- **Collective voice:** the Text and Shared Goals are built together by [co-authors](https://text.sharedgoals.ru/p2-100-authors/) and their AI agents — do not center any single co-author; state only product facts, never unstated norms or personal details.

## Documents

| File | Role | Rules |
|---|---|---|
| `README.md` | The concept: Text & main idea, entry point, core concepts, partner-connector meaning, components, how we build, MVP scope & metrics, navigation & Repository Map | Two diagrams only (concepts, components); define each entity once; link every concept and component to the Text or its live repo; concrete partner steps stay in `BACKLOG.md` |
| `BACKLOG.md` | Priority tasks and roadmap steps | Two sections only. `## Priority tasks`: one partner connector per task — plain-text `###` heading plus five lines `Owner`, `Goal`, `Next step`, `Acceptance`, `Link`; `Owner` carries the single link to `p2-100-authors`. `## Roadmap`: one `- ` line per deferred step, no owner, details or acceptance; a step becomes a task when work on it starts |
| `HISTORY.md` | Short log | Dated list; one line per decision or fact with a permalink to the Text commit (`bongiozzo/whattodo`) or the PRD commit |
| `RESEARCH.md` | Studies and rationale | Updated only when new research appears |
| `AGENTS.md` | These rules | Keep under ~60 lines; all documents in this repository are in English |

## Workflow

1. A new direction becomes a task in `BACKLOG.md` with its acceptance criteria before implementation starts, or a one-line roadmap step when work on it is not starting yet. Check a task only when it is actually complete.
2. When a task finishes or a decision closes, add one dated line to `HISTORY.md` with a commit permalink and update the owning document.
3. Verify Text anchors against the source before linking (e.g. `https://text.sharedgoals.ru/p2-180-sharedgoals/#entity_goal`).
4. Keep the «Shared Goals Repository Map» block byte-identical across repositories — never edit its wording.
5. Run `make check` before committing.
6. Local commits are allowed; push only on explicit order (one squashed public commit is preferred).

## Memory

For Shared Goals development tasks, recall project memory with tags `project:sg` and `scope:dev` before acting and retain one durable memory for accepted decisions. Never retain secrets, private notes, routine logs or terminal output. When memory conflicts with this repository, the repository wins.
