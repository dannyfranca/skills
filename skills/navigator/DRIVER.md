# Driver

The driver launches sessions and waits for them. It reads the state of the run from the tracker and the run directory: labels, open and closed tickets, and which files exist. It reads no ticket body and no transcript, and it answers no question, so its context stays small for the full run. When the rules do not cover a state, tell the user which work needs a decision.

[`HARNESS.md`](HARNESS.md) says how to launch a session, how to name it, how to wait for it, how to archive it, and how a session wakes the driver.

## Run state

`run.toml` in the run directory is the memory of the driver. Only the driver writes it. Write it before and after each launch, so that a new driver session can continue from it.

```toml
atlas = "<absolute path of the atlas file>"
driver_thread = "<thread id of this driver session, in a harness that has threads>"
waits = ["<ticket id>"]   # each wait that the user knows of
replan_pending = false
offer = []   # epic ids in the last launch offer
build_queue = []   # approved epics that need a slot

[control]
"<node name>" = "user"   # user | navigator

[[wave]]
n = 1
nodes = ["<node name>"]
atlas_commit = "<the newest commit of the atlas file when the wave started>"

[[session]]
role = "decide"
target = "<node name | ticket id | wave number>"   # the same target as in the brief
thread = "<thread id>"
attempt = 1
state = "running"   # running | blocked (build only) | ended
live = true         # only in the entry of a live session
```

## Start

1. Read the config and `run.toml`. A missing `run.toml` is a new run: create it. Write the id of this thread as `driver_thread`: in T3 Code, the capabilities tool gives it as `parentThreadId`. Give this thread the driver name, as the Name part of `HARNESS.md` says.
2. If missing, set `replan_pending` to `false` and use empty lists for `offer` and `build_queue`. Go to [The loop](#the-loop) for all waves, including those with a sign-off.

## The loop

Run these steps at startup, on each wake, and after a user reply. On "launch", queue the last offer as [Build](#build) says before you make a new offer. If the sender of a wake is in its last turn, wait for that turn to end as `HARNESS.md` says.

1. **Check every wave.** Ask the harness for each running or blocked session. For each run that stopped, do [When a session ends](#when-a-session-ends). For a blocked build, keep the same thread. If it resumed, mark it running. If its epic closed, apply the completion rule. Otherwise leave it blocked. At sign-off or restart, give the [build list](#build) if it has entries.
2. **Check for a re-plan.** Set `replan_pending` when a build ends or first becomes blocked, or when the user reports a build. Save the change with the session state. Keep collecting these events during a re-plan.
3. **Update the atlas.** Allow one `replan` at a time, including a charter change. Existing sessions continue. While a re-plan runs, wait for its wake before you dispatch new work.
   - After a completed re-plan, do [Waves](#waves). Save the wave changes and the end of the re-plan together in `run.toml`.
   - If `replan_pending` is true, a built node is still `todo`, or an open ticket has `navigator:shape` and its session ended, use the next free slot for one re-plan. Clear the flag only when you launch that re-plan. Remove the old `replanned` file before each re-plan or retry of that role. Return to step 1 on the next wake.
   - On startup with no re-plan due, do [Waves](#waves) to catch any missed nodes.
4. **Dispatch work.** Apply [Build](#build) to queued epics and [Planning](#planning) to each wave without a sign-off. Give each ready wave a slot before you give one a second slot. Repeat while a launch is possible. End the turn when no more work can start.

A node is **built** when the `built` file names it, or when it has epics and each one is closed. With an `unreadable` tracker, only the `built` file tells.

## Waves

1. When the re-plan closed the initiative and removed the atlas file, tell the user and stop.
2. Keep each wave number, its original `atlas_commit`, and its members. Apply renames from `replanned` to the same entries, control keys and directories. Retire removed nodes. Skip empty waves. If a node gains a blocker, hold it in its wave until it is ready again.
3. Calculate the frontier from the current atlas. Take **every** non-external `todo` node whose blockers are all `done` and that belongs to no wave. If there are none, return to the loop.
4. Put all these nodes in one new `[[wave]]` with the next number and the current atlas commit. Create `wave-<n>/`. Check that every eligible node belongs to exactly one wave, even when there are fewer free slots than nodes.

## Planning

`SKILL.md` says which issue is the map of a node, and which tickets belong to the wave. A map is **charted** when it has the label `navigator:charted`. A ticket is **held** when it has the label `navigator:parked` (it waits for the user) or `navigator:shape` (it waits for the re-plan), or when it is open with the label `navigator:waiting` (it waits for a person). A ticket **can start** when it is open, its map is charted, each ticket that blocks it is closed, and it is not held and has no `navigator:draft` label.

While `ask` or `review` runs, wait in that wave. Otherwise use the first applicable row for each wave. Skip targets that have a running session, nodes outside the frontier, and launches that have no slot. A wait applies only to its wave. After a correction, use the same wave for the work that must run again and for its delta review.

| State in this wave | Dispatch |
| --- | --- |
| A node has no charted map and no held ticket | `plan` for each such node |
| A ticket can start | One session for each such ticket. Use `decide` for `wayfinder:grilling`, `proto` for `wayfinder:prototype`, and `research` and `task` for their types. Launch `proto` first. |
| A session that is not live is running | Wait for the next session to end in this wave |
| A ticket has the label `navigator:parked` | `ask` for this wave |
| A node has no `split.md`, and its map is charted and has no open ticket | `spec` for each such node |
| A live session is running, a node has a blocker, or a ticket is held | Wait for the session, blocker, or ticket |
| Each node has a `split.md` and all tickets are closed | `review` for this wave |

## Slots

A `plan`, `decide`, or `proto` launch for a node with the control `user` is live. Write `live = true` in its entry and tell the user the thread name.

Across all waves, use `max_live_sessions` for live sessions and `max_parallel_sessions` for all other running sessions. A blocked build keeps its target and uses no slot. If a build resumes when all slots are in use, let the sessions continue and wait for capacity before the next launch.

## Build

Put the **build list** first in the message. Use the links in all `signed-off` files. List each open epic once. Omit queued, running and blocked builds. Include each document that needs acceptance and each external node that is `todo`. Leave out empty parts.

```markdown
**Build**: one session for each epic
- [#<n> <epic title>](<epic URL>): <node> · `/<implement skill> #<n>`
- <node>: document at <path of its `spec.md`>

**Waits for others**
- <external node>: <owner> · <done signal>

Say "launch" to start one 🔨 session for each epic, or build by hand and run `/navigator <atlas path>` after.
Say "<node> is built", and what changed, when a document is accepted or when other people built a node.
Say "explain <node>" to ask questions in a separate thread.
```

Save the epic ids in the launch offer as `offer`. Omit the launch line when there are none. The implement skill is the build skill of the project rule. With the build skill `none`, leave out each command and the launch line. With an `unreadable` tracker, give one line for each epic of a node that is not built, and the user says "<node> is built" for each one.

When the user says launch, move only the offered ids to `build_queue` and clear `offer`. With the build skill `none`, keep both lists empty. Before each launch, check the queue against the tracker, the atlas and `run.toml`. Remove closed epics and those with a running or blocked build. Hold any node outside the frontier. Use free slots for the remaining epics. Remove each id as you record its build session.

Launch one `build` session for each approved open epic with the `implementation` model and effort. Name it and brief it with this template:

```
Name: 🔨 #<n> | <initiative name> | <node>
Brief:
/<implement skill> #<n>
When the epic is closed or blocked, send "build #<n> ended" to <driver_thread> with the thread send tool.
```

## Other commands

When the user says "explain <node or ticket>", launch one session with the `thinking` model and effort. Do not add it to `run.toml`: it has no completion state and no wake step. Name it and brief it with this template:

```
Name: 💬 <initiative name> | explain | <node or ticket>
Brief:
Explain <node or ticket> of the initiative <initiative name> to the user. Read the atlas file, the map of the node with its tickets and ledger, the epic with its PRs if they exist, and the files of the node in <run directory>. Start with a short summary, then answer the questions of the user. Read only: when the user wants a change, tell them to say it to the driver.
```

Give the user the thread link once, at launch. From then on, the thread belongs to the user. Leave it out of all status reports, checks and cleanup.

When the user says "course <topic>", launch the course session of `HARNESS.md`.

When the user says "status", give the status as [`STATUS.md`](STATUS.md) says.

## Control

When the user says "control <node> user" or "control <node> navigator", write the value in `[control]`, and confirm in one line. The value applies to each session that the loop launches after: a session that runs keeps the control that it started with.

When the new value is `navigator` and the atlas file has no `## Charter` section, do not write the value. Wait for any current re-plan to end. Launch `replan` with the target `charter <node>` as a live session. Its completion state is the `## Charter` section in the atlas file: when it is true, write the value.

After each `replan`, remove each `[control]` key that names no node of the atlas, and tell the user.

## People

After each session ends, find each ticket with the label `navigator:waiting` that `waits` in `run.toml` does not list. Add it to `waits`, and tell the user in one line: the ticket name with its link, and that its newest draft is a message to send.

When the user gives the answer of a person ("answer <ticket>: <words>") or an assumption ("assume <ticket>: <words>"), launch `answer` for that ticket, with the line `Answer: <words>` or `Assume: <words>` in the brief. When the words do not tell which ticket, ask. Remove a ticket from `waits` when it does not have the label.

When an `answer` session ends and its ticket has the label `navigator:parked`, the answer came after the sign-off of its wave: launch `ask` for that wave.

## Built

When the user says that a node is built, add one line to the `built` file in the run directory: the date, the node name, and what the user said that changed. Then take the pass again: the re-plan sets the node to `done`.

## When a session ends

The driver never stops a session. When the harness reports that a run stopped, check the completion state for its target.

| Role | Complete when |
| --- | --- |
| `plan` | The map is charted or one of its tickets is held |
| `decide`, `research`, `proto`, `task` | The ticket is closed or held |
| `spec` | The node has `split.md` or a ticket of its map is held |
| `ask` | No ticket of the wave has the label `navigator:parked` |
| `replan` | The first line of `replanned` is `done`. For a charter change, use [Control](#control). |
| `answer` | The ticket has no `navigator:waiting` label, or it is closed after an `Assume` line |
| `build` | The epic is closed, or the tracker is `unreadable` and the user confirmed the node is built |
| `review` | The wave has a `signed-off` file, a ticket of the wave is open, or a node of the wave has no `split.md` |

Use the result for this session only.

| Role | Completion state | The session | Do |
| --- | --- | --- | --- |
| All | True | Ended | Set its state to `ended`, and archive its thread as `HARNESS.md` says |
| `build` | False | Blocked | Set its state to `blocked`. Tell the user the thread name once. Keep that thread for the next wake. |
| `ask`, `review`, `replan` with `waiting` in `replanned`, and each live session | False | Waits for the user | Keep its state and its thread as they are, and do the Wake part of `HARNESS.md` |
| All others | False, `attempt = 1` | Failed | Set its state to `ended`, archive its thread, and launch the session one more time with `attempt = 2` |
| All others | False, `attempt = 2` | Failed two times | Set its state to `ended`, and keep its thread active: the user reads it to find the fault. Add the label `navigator:parked` to the ticket, with a comment that says "Blocked: the session failed two times". For a role whose target is not a ticket, stop and tell the user. |

Use `attempt = 1` for each new launch.
