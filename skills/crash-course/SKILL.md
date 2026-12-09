---
name: crash-course
description: "Chart the shortest course from what you know to a goal, and make it as short videos."
disable-model-invocation: true
---

A **crash course** takes the user from what they know to a goal on the shortest way. It charts a **course**: a graph of **lessons** that starts at **anchors** in the knowledge of the user and ends at the goal. The target is understanding now. Long-term retention belongs to `/teach`.

Call: `/crash-course <goal> [sources] [fast]` starts **New**. `/crash-course <course path> <request>` continues a course. The word `fast` or `verify` in a call sets the **mode** of the course.

## Check

A **check** is one claim or mechanism in one sentence: "A LoRA adds a low-rank matrix to frozen weights." A topic name ("LoRAs") is not a check: the user can say yes to a name and not know the mechanism.

Ask checks in rounds: a numbered list, one line each. The user answers each with `yes`, `no`, or `partly`.

An **explain-back** is the strong form. Ask the check as a question. The user answers in one line. Then show the claim, and the user says if the two agree. A check that passes is **verified**.

## Knowledge

`~/.agents/knowledge/<domain>.md` holds what the user knows, one line for each check: `- <check> (<date>, <course slug>)`, with `verified` as a third item when the check passed an explain-back. A domain is a wide field (`machine-learning`, `finance`). List the directory before you add a domain. Read only the domains that the goal touches.

- Add a check when the user answers `yes`. A `yes` on an entry that exists changes nothing.
- When a check passes an explain-back, write its line again: the date of today, the slug of this course, and `verified`.
- Knowledge fades. When the course builds on an entry, show it in the round with `yes` already set, so that the user can change it.
- Delete an entry when the user changes it or is lost at it.

## Mode

A wrong `yes` on an anchor breaks each lesson above it. The mode says how much proof an anchor needs.

- `verify` is the default. Each anchor needs an explain-back, unless its knowledge entry is `verified`.
- `fast` trusts each `yes` on an anchor. It is for a field that the user knows well.

Two rules apply in both modes:

- Each goal check needs an explain-back.
- When the user is lost at a lesson or fails one of its checks, each anchor of that lesson needs an explain-back, unless its entry is `verified` with the slug of this course.

## Course

The course is `~/crash-course/<slug>/course.md`. Beside it: `research/`, `videos/`, `cards/`, and the page `index.html`.

- **Anchor**: a check that the user holds and that a lesson builds on. An anchor can come from another field, when the user knows a mechanism of the same shape.
- **Lesson**: one concept that the user does not hold. It builds on anchors and earlier lessons, and it gives checks. An **edge** from A to B means that B builds on a check that A gives.
- **Medium**: each lesson is a `video`, also when the concept is small: a small concept makes a short video. A lesson is a `card` only when the user asks for a card for it. A card is one still image in the style of `explainer-video`.
- **Size**: the user prefers lessons of 5 minutes or less. A dense concept that a split would break stays one lesson.
- **Fog**: a part of the course that is charted and not made: an optional side branch, or an area whose lessons depend on how earlier lessons land. A request of the user opens a patch.

The user watches and scans: all text for the user is labels and one-line bullets.

````markdown
# <Goal name>

Mode: `verify` | `fast`

## Goal checks

- <check>

## Terms

- **<term>**: <one meaning, the same in each lesson>

## Graph

```mermaid
flowchart TD
  k[<Anchor>]:::anchor --> a[<Lesson name>]:::made --> b[<Lesson name>]:::todo
  b -.-> f[<Fog patch>]:::fog
  classDef anchor fill:#d4edda,stroke:#28a745
  classDef todo fill:#fff,stroke:#333
  classDef made fill:#cfe2ff,stroke:#0d6efd
  classDef learned fill:#d4edda,stroke:#28a745
  classDef fog fill:#eee,stroke:#999,stroke-dasharray: 5 5
```

## Lessons

### <Lesson name>

- **Concept**: <the one concept, in one line>
- **Builds on**: <anchors and earlier lessons>
- **Gives**: <checks>
- **Metaphor**: <the visual metaphor, so that later lessons continue it>
- **Medium**: `video` | `card`
- **Status**: `todo` | `made` | `learned`
- **Asset**: <path, added when it is `made`>

## Fog

<each patch: the area, and what opens it>
````

## New

1. **Research.** Facts come from subagents with a fresh context window: one that reads the sources, or one that calls the Skill tool with "research" when there are no sources. Each saves its report in `research/`. Done when you can write the goal as checks and name each concept between a newcomer and the goal.
2. **Settle the goal.** Call the Skill tool with "grilling" to settle the purpose and the scope: what the user must do or decide with this knowledge. Then write the goal checks: as many as the goal needs. Show them, and do not wait for the user to accept them.
3. **Find the anchors.** Go backward from each goal check: which checks does it need? Ask those in a round. A `yes` ends its branch. A `no` or a `partly` goes one level down, into the next round. Then give each `yes` that a lesson will build on the proof that **Mode** names; an explain-back that fails becomes a `no`. Done when each branch ends at an anchor that the mode accepts.
4. **Chart the course.** Each `no` and each `partly` belongs to a lesson. Write the course file. Done when a lesson gives each goal check, each lesson builds only on anchors and earlier lessons, and each term has one meaning. Do not ask the user to accept the course: the user cannot judge a course in a field that they do not know.
5. **Show the plan.** Build the page with no assets and open it for the user. Do not wait for an answer: start step 6 immediately. When the user asks for a change while the lessons are in work, stop only the subagents of the lessons that the change touches, then start **Re-plan**.
6. **Make the lessons.** Start one subagent for each lesson, all in parallel, each with the lesson brief. Done when each lesson is `made` and has its asset.
7. **Open the page.** Fill the page and open it. Tell the user the three requests of **Continue**.

### Lesson brief

`explainer-video` is the directory beside the directory of this file.

```
Make the lesson "<lesson name>" of the course at <course path>.
Read the course file first: Terms, the entry of this lesson, and the entry of each lesson that it builds on.

- Viewer: holds each check under Builds on, and nothing more of this subject.
- Start from Builds on, teach the Concept, and use the Metaphor. Continue the terms and the metaphors of the earlier lessons.
- The plan questions are the checks under Gives.
- Medium: <video | card>. Follow <path of explainer-video/SKILL.md>, with `out=<course directory>/<videos | cards>`<, and `still` for a card>.

Reply with the path of the asset.
```

## Continue

| The user | Do |
| --- | --- |
| Asks a question about a lesson | Answer in the chat. The course stays as it is. |
| Says that lessons are complete | **Finish** |
| Is lost at a lesson, opens a fog patch, or asks for a change | **Re-plan** |

### Finish

1. Ask the checks of the completed lessons in one round. Do an explain-back on each goal check whose lessons are all complete.
2. Set each lesson whose checks are all `yes` to `learned`, and update the knowledge and the page.
3. Start **Re-plan** for each `no` and each `partly`.

Done when each goal check passed its explain-back, or the user stops.

### Re-plan

1. **Name the target**: the lesson or the check that the user is lost at, the fog patch, or the change. Delete its entries from the knowledge.
2. **Find the anchors** of the target, as in step 3 of New. For a target that the user is lost at, use the lost rule of **Mode**.
3. **Change the course**: add the lessons, the edges, and the terms.
4. **Make** the new lessons, and make the target lesson again. Each other lesson stays, unless the user names it.
5. **Update the page.**

## The page

Copy [`assets/page.html`](assets/page.html) to `index.html`. Replace the `<title>` and all between the comments `content` and `/content`, and change nothing else. Build each part from the classes that the template shows. Each colour is a `var(--name)` token from the top of the template, also in an SVG attribute. Each asset is a path relative to the page.

1. **The graph**, as inline SVG: anchors, lessons with a colour for each status, fog. Each lesson name links to its section.
2. **One section for each lesson**, in the order to watch: the concept, what it builds on, the video or the card, and its checks.
3. **The goal checks**, as questions.
4. **The fog**.

Done when each lesson shows one time and each asset opens with the network off.
