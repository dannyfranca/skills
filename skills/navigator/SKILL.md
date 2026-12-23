---
name: navigator
description: "Plan a big initiative with few stops for the user: one live kickoff, a stop only for scope, and one review for each wave."
disable-model-invocation: true
---

In a planning session, the user confirms most of the agent's recommendations and changes only a few. **Navigator** moves the user's time to the few: a live kickoff, the decisions that only the user can make, and one review for each **wave**. All other decisions are made without the user and recorded, so that the review can change them later.

Navigator adds no planning method. `atlas` charts the initiative as nodes, and `wayfinder` finds the way through each node as decision tickets. Navigator runs both and gives the answers that those skills expect from the user. The end of each wave is always a spec and a ticket split for each node, or the document of a node whose destination is a document.

## Words

- **Charter**: what the user settled at the kickoff. It is the Goal, the Non-goals, and the `## Charter` section of the atlas file.
- **Tier**: who decides a question. A **reserved** decision changes the scope of the plan, or the charter lists it and it changes the build. It belongs to the user. All others belong to the session, which takes its own recommendation.
- **Park**: set a decision aside for the user and continue with all work that it does not block.
- **Memo**: the text that brings one parked decision to the user.
- **Ledger**: the record on each ticket of who decided what. It tells each session what the user has seen.
- **Wave**: a fixed group of nodes that become ready to plan together. Each group has its own review. Waves can plan, review, and build at the same time.
- **Driver**: the session that launches all other sessions. It makes no decision.
- **Control**: who decides in a node: `navigator` or `user`. The `[control]` table of `run.toml` holds the value of each node. A node with no value takes the `Control` of the project rule.
- **Live session**: a session that works with the user in its thread. A `plan`, `decide`, or `proto` session of a node with the control `user` is live.
- **Person**: someone other than the user who decides a question of the initiative. The `## People` section of the atlas file lists each one. Navigator contacts no person: the user sends each message and brings each answer.
- **Wait**: a question for a person. Its ticket has the label `navigator:waiting` and a message draft.
- **Assumption**: the answer that the plan takes for a person until the person answers. Its ticket is closed and keeps the label `navigator:waiting`.
- **External node**: a node that other people build. Its entry has an `Owner`. It gets no map and no wave.
- **Wake step**: the last line of the brief. It tells the driver that the session ended. When the brief has none, [`HARNESS.md`](HARNESS.md) gives it.

## The stops

A session talks to the user only at these stops:

| Stop | Session | When |
| --- | --- | --- |
| Kickoff and node checkpoint | `chart` | One time, at the start |
| Live session | `plan`, `decide`, `proto` | In a node with the control `user` |
| Parked batch | `ask` | When no ticket of the wave can start without the user |
| Re-plan checkpoint | `replan` | For a reserved decision, a conflict with work in progress or published work, or to settle the charter |
| Wave review | `review` | One time for each wave, and again for each delta |

In all other sessions, a question for the user becomes a parked decision.

## Where things are

- **Atlas file**: `docs/initiatives/<slug>/README.md` in the repo, as `atlas` defines it. With a private plan, [`PRIVATE.md`](PRIVATE.md) gives this place and each other place of this list.
- **Atlas path**: the argument that names the initiative. It is the atlas file, its directory, or the slug alone: `docs/initiatives/<slug>/README.md`, `docs/initiatives/<slug>` and `<slug>` name the same atlas file. An argument is an atlas path only when that atlas file exists. If the file does not exist, the argument is a loose idea.
- **Run directory**: `~/.atlas/<repo name>/<slug>/`. It is not committed. It holds the checkpoint view, `run.toml`, the `built` file, and one `wave-<n>/` directory for each wave with the reports, the videos, and one `<node name in kebab-case>/` directory for each node with its spec and its split. `run.toml` lists the nodes of each wave and the control of each node. The `chart` role writes its first `[control]` table, and after that only the driver writes it. The `built` file has one line for each node that the user said is built, and only the driver writes it.
- **Map of a node**: the issue with the label `wayfinder:map` and the title `<initiative name>: <node name>`. The tickets of a wave are the child tickets of the maps of its nodes.
- **Principles**: `docs/agents/principles.md` in the repo (what each plan for this product must respect) and `~/.agents/principles.md` (how the user works in all repos). A principle answers a question in the same way as an answer from the user.
- **Config**: `~/.agents/navigator.toml`. A `.agents/navigator.toml` in the repo replaces it key by key. With no home file, copy [`assets/navigator.toml`](assets/navigator.toml) there, and ask the user for each `<model>` before the first launch. A key that is in neither file takes the value of `assets/navigator.toml`.
- **Project rule**: the first section of `~/.agents/PROJECTS.md` whose `Match` covers the repo. It names the people, the place of the plan, the tracker, the ticket skill, the build skill, and the default control. [`SETUP.md`](SETUP.md) defines the section and writes it.
- **Tracker**: the tracker doc that the project rule names says how labels, blocking, and child issues work. Where the tracker has no labels, a `Labels:` line in the ticket holds them.

**Run a skill** means: call the Skill tool with its name. When the tool does not offer the skill, read its `SKILL.md` in the skills directory and follow it.

## Invocation

| Arguments | Role | Read |
| --- | --- | --- |
| A loose idea | `chart` | [`CHART.md`](CHART.md) |
| An atlas path | `driver` | [`DRIVER.md`](DRIVER.md) |
| `replan <atlas path>`, then nothing or `charter <node>` | `replan` | [`CHART.md`](CHART.md) |
| `plan`, `decide`, `research`, `proto`, `task`, or `spec`, then `<atlas path> <target>` | The named role | [`WORK.md`](WORK.md) |
| `ask <atlas path> <wave>` | `ask` | [`ASK.md`](ASK.md) |
| `answer <atlas path> <ticket>` | `answer` | [`PEOPLE.md`](PEOPLE.md) |
| `review <atlas path> <wave>` | `review` | [`REVIEW.md`](REVIEW.md) |
| `shadow`, then no path or the directory of an earlier shadow run | `shadow` | [`SHADOW.md`](SHADOW.md) |
| `status <atlas path>` | `status` | [`STATUS.md`](STATUS.md) |
| `setup` | `setup` | [`SETUP.md`](SETUP.md) |

Each session has one role and one target. Read the project rule first: when it has a private plan, read `PRIVATE.md` before each other file, because it says where the atlas file is. Before the first step of the role, read the config, the project rule, the two principles files, and the Goal, Non-goals, Charter, and People of the atlas file. For a target that is a node or a ticket, read also the control of its node. The `chart` role writes the atlas file, so it reads only the config, the project rule, and the principles. The `driver` role and the `status` role read only the config and the project rule. When the `chart` role or the `driver` role finds no project rule, or a project rule that lacks an item of `SETUP.md`, it does `SETUP.md` first. The `shadow` role is not part of a run: it measures the tiers, and it reads only the config. The `setup` role is not part of a run: it reads only what its steps name.

When the context starts with a summary of earlier work, read again the file of the role and each file that it names. The driver also does its Start part again.
