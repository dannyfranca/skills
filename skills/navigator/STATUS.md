# Status

The `status` role tells the user where the run is, in one message. It reads `run.toml`, the atlas file, the files of the run directory, and the labels and the state of the tickets. It reads no ticket body, and it changes nothing. The driver gives the same message when the user says "status".

Use this template, and leave out a part that has no line:

```markdown
**<initiative name>**: wave <n>

**Waits for you**
- <thread name>
- <count> parked decisions: the `ask` session starts when no ticket can start without you

**Nodes**
| Node | Control | State |
| --- | --- | --- |
| <node name> | user | <state> |

**Build**
- <each line of the build list of `DRIVER.md`>
```

- **Waits for you** has one line for each session of `run.toml` with `state = "running"` that is live, or that has the role `ask`, `review`, or `build`.
- **State** is the first that is true: `built` (each epic of the node is closed), `signed off`, `in review` (each node of its wave has a `split.md`), `split ready`, `<closed> of <count> tickets`, `no map`, `later wave` (the node is in no wave).
