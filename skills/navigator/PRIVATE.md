# Private plan

For a project rule with `Plan: private <project>`. The team sees the published tickets and the documents, and not the plan. No session commits a file of the plan to a repo of the team.

## Where things are

| Thing | Place |
| --- | --- |
| Atlas file | `~/.atlas/<project>/<slug>/README.md`, with `research/` and `adr/` beside it |
| Run directory | The directory of the atlas file |
| Project principles | `~/.atlas/<project>/principles.md` |
| Glossary | `~/.atlas/<project>/GLOSSARY.md` |
| Map of a node | `maps/<node name in kebab-case>/map.md` in the run directory |

An atlas path is the atlas file, its directory, or the slug alone.

The Precedent part of `DECIDE.md` reads these places, and the maps of each initiative in `~/.atlas/<project>/`.

## Git

`~/.atlas/<project>/` is a git repo. The `chart` role creates it with no remote, and with a `.gitignore` that has `run.toml`, `built`, `replanned`, `*.html`, and `*.mp4`. Where a skill says to commit and push, commit there. Push only when the repo has a remote: the user adds one when they want a copy of the plan outside this machine. When a push is rejected, pull with rebase and push again. Before its wake step, each session commits the files that it changed, and only those.

The re-plan that closes the initiative deletes only the atlas file.

## Tracker

The maps and their tickets use the local-markdown tracker: `issue-tracker-local.md` of the skill `setup-matt-pocock-skills` is the tracker doc, with these changes:

- The root is `maps/` in the run directory, in place of `.scratch/`.
- A `Labels:` line near the top holds the labels. No label needs to be created.
- A ticket is closed when it has `Status: resolved`. To open it again, remove that line.
- Each memo, message draft, and ledger block goes under `## Comments`, with its date.
- The link of a ticket is its path.

The tracker of the project rule gets only what the wave review publishes.
