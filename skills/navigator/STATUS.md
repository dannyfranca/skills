# Status

The `status` role tells the user where the run is, in one message. It reads `run.toml`, the atlas file, the files of the run directory, and the labels and the state of the tickets. Of a ticket body, it reads only the `**To**` line of a message draft. It changes nothing. The driver gives the same message when the user says "status".

Use this template, and leave out a part that has no line:

```markdown
**<initiative name>**

**Waits for you**
- <thread name>
- <count> parked decisions: the `ask` session starts when no ticket can start without you

**Waits for others**
- <person>: <ticket name>, <n> days
- <owner>: <external node>

**Assumptions**
- <ticket name>: assumed for <person>, <n> days

**Nodes**
| Wave | Node | Control | State |
| --- | --- | --- | --- |
| <n or —> | <node name> | user | <state> |

**Build**
- <each line of the build list of `DRIVER.md`>
```

- **Waits for you** lists each blocked build, each re-plan at a checkpoint, and each running live, `ask`, or `review` session. Give the wave number where it applies.
- **Waits for others** has one line for each open ticket with the label `navigator:waiting`. The person and the date come from the `**To**` line of its newest message draft. It has one line also for each external node that is `todo`.
- **Assumptions** has one line for each closed ticket with that label.
- Include nodes from all waves. **State** is the first that is true: `built` (as `DRIVER.md` defines it), `external`, `build blocked`, `building`, `build queued`, `signed off`, `in review` (each node of its wave has a `split.md`), `split ready`, `<closed> of <count> tickets`, `no map`, `later wave` (the node is in no wave).

In a status session, when the user asks for a nudge, write a short second message for that person from the message draft of the ticket.
