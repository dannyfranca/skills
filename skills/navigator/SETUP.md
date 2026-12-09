# Setup

Setup writes the project rule of this repo: one section of `~/.agents/PROJECTS.md`.

## The section

- **Match**: one or more patterns. A pattern with a `*` is for the `origin` remote, written as `<host>/<owner>/<repo>`. A pattern that starts with `/` or `~` is a path that contains the repo.
- **Control**: who decides in a node that the user gave no control: `navigator` or `user`.
- **People**: `none` when the user alone decides in this project. In all other cases, each person who decides in most initiatives: the name, what they decide, and the channel that reaches them.
- **Plan**: `in repo`, or `private <project>` when the team must not see the plan. [`PRIVATE.md`](PRIVATE.md) says where a private plan is.
- **Tracker**: the tracker, and the doc that says how to use it. Add `unreadable` when no session can read the state of a ticket there.
- **Tickets**: the skill that publishes a ticket split, or `none`. Then the ticket size and each convention of the team.
- **Build**: the skill that builds a published epic, or `none`.

## Steps

1. **Read the state**: the remote and the path of the repo, the tracker doc of the repo, each installed skill whose name starts with `to-tickets` or `implement`, and each section of the file. With no file, create it with the title `# Projects`.
2. **Offer the sections that exist.** When a section matches this repo already and lacks an item, go to step 3 for that item. In all other cases, ask the user: the rules of one of them, or a new section. For an existing section, add a pattern for this repo to its `Match`, and go to step 4.
3. **Fill a new section.** Run `chat-wizard`, with one stage for each item that the state does not settle. Give your proposal in each stage.
4. **Show the section**, and write it when the user approves it.

Done when the first section that matches this repo is the one that the user approved, and it has each item.
