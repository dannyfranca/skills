# Driver

The driver launches sessions and waits for them. It reads the state of the run from the tracker and the run directory: labels, open and closed tickets, and which files exist. It reads no ticket body and no transcript, and it answers no question, so its context stays small for the full run. Each state has one dispatch in the table below. When a state is not in the table, stop and tell the user.

[`HARNESS.md`](HARNESS.md) says how to launch a session, how to name it, how to wait for it, how to archive it, and how a session wakes the driver.

## Run state

`run.toml` in the run directory is the memory of the driver. Only the driver writes it. Write it before and after each launch, so that a new driver session can continue from it.

```toml
atlas = "<absolute path of the atlas file>"
driver_thread = "<thread id of this driver session, in a harness that has threads>"
waits = ["<ticket id>"]   # each wait that the user knows of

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
state = "running"   # running | ended
live = true         # only in the entry of a live session
```

## Start

1. Read the config and `run.toml`. A missing `run.toml` is a new run: create it. Write the id of this thread as `driver_thread`: in T3 Code, the capabilities tool gives it as `parentThreadId`. Give this thread the driver name, as the Name part of `HARNESS.md` says.
2. For each session with `state = "running"`, ask the harness for its state. Wait for those that still run. For each of the others, do the part [When a session ends](#when-a-session-ends).
3. When there is no wave, go to [Next wave](#next-wave). In all other cases, go to [The loop](#the-loop).

## Next wave

1. When the newest wave has a `signed-off` file, a build can have changed the atlas: launch `replan` and wait for it.
2. When the atlas file is gone, the initiative is complete. Tell the user, and stop.
3. The new wave is each frontier node of the atlas that is in no earlier wave and is not external. When there is none, give the user the **build list**, and stop.
4. Add the wave to `run.toml` with its `atlas_commit`, create `wave-<n>/`, and go to the loop.

## The loop

`SKILL.md` says which issue is the map of a node, and which tickets belong to the wave. A map is **charted** when it has the label `navigator:charted`. A ticket is **held** when it has the label `navigator:parked` (it waits for the user) or `navigator:shape` (it waits for the re-plan), or when it is open with the label `navigator:waiting` (it waits for a person). A node is **built** when the `built` file names it, or when it has epics and each one is closed. With an `unreadable` tracker, only the `built` file tells. A ticket **can start** when it is open, its map is charted, each ticket that blocks it is closed, and it is not held and has no `navigator:draft` label.

Start each pass with the sessions. When a wake line started the turn, the session that sent it can be in its last turn: wait until its run stopped, as `HARNESS.md` says. Then ask the harness for the state of each session with `state = "running"`, and do the part [When a session ends](#when-a-session-ends) for each one whose run stopped. Thus the driver also finds a session that sent no wake line.

A row is true only for a target that no running session has. Then take the first row that is true:

| State | Dispatch |
| --- | --- |
| A node of the wave has no charted map, and no ticket of its map is held | `plan` for each such node |
| A ticket can start | One session for each such ticket: `decide` for `wayfinder:grilling`, `proto` for `wayfinder:prototype`, `research` and `task` for their types. Launch `proto` sessions first. |
| A session that is not live is running | Wait for the next session to end |
| A ticket has the label `navigator:shape`, or the `built` file names a node that is `todo` in the atlas file; and no live session is running | `replan` |
| A ticket has the label `navigator:parked` | `ask` for the wave |
| A node of the wave has no `split.md`, and its map is charted and has no open ticket | `spec` for each such node |
| A live session is running | Wait for the next session to end |
| An open ticket has the label `navigator:waiting` | Tell the user each such ticket, and stop: the user brings the answer, or gives an assumption. |
| Each node of the wave has a `split.md`, and the wave has no `signed-off` file | `review` for the wave |
| The wave has a `signed-off` file, and a node of the wave is not built | Give the user the **build list**, and stop. |
| The wave has a `signed-off` file | Go to [Next wave](#next-wave). |

The **build list** is the first part of the message. The published spec of each node is an epic: the `signed-off` files have the links. Use this template, with one line for each open epic, for each document of a node that is not built, and for each external node that is `todo`. Leave out a part that has no line. Each epic runs in its own session, so each line has its own command:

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

The implement skill is the build skill of the project rule. With the build skill `none`, leave out each command and the launch line. With an `unreadable` tracker, give one line for each epic of a node that is not built, and the user says "<node> is built" for each one.

When the user says launch, launch one `build` session for each open epic, with the `implementation` model and effort. Name it and brief it with this template:

```
Name: 🔨 #<n> | <initiative name> | <node>
Brief:
/<implement skill> #<n>
When the epic is closed or blocked, send "build #<n> ended" to <driver_thread> with the thread send tool.
```

When the user says "explain <node or ticket>", launch one session with the `thinking` model and effort. Do not add it to `run.toml`: it has no completion state and no wake step. Name it and brief it with this template:

```
Name: 💬 <initiative name> | explain | <node or ticket>
Brief:
Explain <node or ticket> of the initiative <initiative name> to the user. Read the atlas file, the map of the node with its tickets and ledger, the epic with its PRs if they exist, and the files of the node in <run directory>. Start with a short summary, then answer the questions of the user. Read only: when the user wants a change, tell them to say it to the driver.
```

When the user says "course <topic>", launch the course session of `HARNESS.md`.

When the user says "status", give the status as [`STATUS.md`](STATUS.md) says.

A `plan`, `decide`, or `proto` launch for a node with the control `user` is a live session: write `live = true` in its entry, and tell the user the name of its thread. Keep at most `max_live_sessions` live sessions running: at that number, no row is true for a target whose launch is live. A live session takes no place of `max_parallel_sessions`.

Keep at most `max_parallel_sessions` sessions that are not live running. At that number, wait for the next session to end, and then take the pass again. A session that waits for the user is still running, as [When a session ends](#when-a-session-ends) says.

A `replan` can add, remove, or rename nodes. After each one, write the nodes of the wave again: each frontier node of the atlas that is in no earlier wave and is not external.

The table also carries a correction from the wave review. The review opens the tickets that must run again and deletes the splits that depend on them, and then the rows above bring the wave back to `review`.

## Control

When the user says "control <node> user" or "control <node> navigator", write the value in `[control]`, and confirm in one line. The value applies to each session that the loop launches after: a session that runs keeps the control that it started with.

When the new value is `navigator` and the atlas file has no `## Charter` section, do not write the value. Launch `replan` with the target `charter <node>` as a live session. Its completion state is the `## Charter` section in the atlas file: when it is true, write the value.

After each `replan`, remove each `[control]` key that names no node of the atlas, and tell the user.

## People

After each session ends, find each ticket with the label `navigator:waiting` that `waits` in `run.toml` does not list. Add it to `waits`, and tell the user in one line: the ticket name with its link, and that its newest draft is a message to send.

When the user gives the answer of a person ("answer <ticket>: <words>") or an assumption ("assume <ticket>: <words>"), launch `answer` for that ticket, with the line `Answer: <words>` or `Assume: <words>` in the brief. When the words do not tell which ticket, ask. Remove a ticket from `waits` when it does not have the label.

When an `answer` session ends and its ticket has the label `navigator:parked`, the answer came after the sign-off of its wave: launch `ask` for that wave.

## Built

When the user says that a node is built, add one line to the `built` file in the run directory: the date, the node name, and what the user said that changed. Then take the pass again: the re-plan sets the node to `done`.

## When a session ends

The harness says when the run of a session stopped, as `HARNESS.md` says. The time that a session runs says nothing: a session can run for an hour, so the driver never stops a session. A run that stopped has three causes: the session ended, it asks the user a question, or it failed. The completion state of the role tells them apart: the map is charted or one of its tickets is held (`plan`), the ticket is closed or held (`decide`, `research`, `proto`, `task`), `split.md` exists or a ticket of the map is held (`spec`), no ticket of the wave has the label that the session was launched for (`ask`, `replan`), and for `replan` the atlas file has no `todo` node that the `built` file names, the ticket does not have the label `navigator:waiting`, or it is closed after an `Assume` line (`answer`), the epic is closed (`build`), the wave has a `signed-off` file, or a ticket of the wave is open, or a node has no `split.md` (`review`).

| Role | Completion state | The session | Do |
| --- | --- | --- | --- |
| All | True | Ended | Set its state to `ended`, and archive its thread as `HARNESS.md` says |
| `ask`, `review`, `build`, and each live session | False | Waits for the user | Keep its state and its thread as they are, and do the Wake part of `HARNESS.md` |
| All others | False, `attempt = 1` | Failed | Set its state to `ended`, archive its thread, and launch the session one more time with `attempt = 2` |
| All others | False, `attempt = 2` | Failed two times | Set its state to `ended`, and keep its thread active: the user reads it to find the fault. Add the label `navigator:parked` to the ticket, with a comment that says "Blocked: the session failed two times". For a role whose target is not a ticket, stop and tell the user. |

A launch from the loop table is always `attempt = 1`. Thus the active list of the user shows only the threads that need the user.
