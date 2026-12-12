# Chart and re-plan

The two roles that write the atlas file. Both talk to the user.

## chart

The kickoff. It is the one long live session of the initiative, so settle here all that the later sessions cannot settle without the user.

Run `atlas` in its Chart mode, with these changes:

1. **Step 1 also settles the charter and the people.** Grill the user until each item has an answer:
   - **Non-negotiables**: the constraints that no decision can break.
   - **Reserved decisions**: the decisions that the user keeps, in addition to the scope decisions that [`DECIDE.md`](DECIDE.md) reserves.
   - **Core domain model**: each term that decisions in two or more nodes will depend on. Write the terms to the glossary as `domain-modeling` says.
   - **People**: each person other than the user who decides a question of this initiative: the name, what they decide, and the channel. Start from the `People` of the project rule. When that item is `none`, skip this item.

   When the `Control` of the project rule is `user`, settle only the core domain model and the people. The non-negotiables and the reserved decisions wait until a node gets the control `navigator`.
2. **Step 2 also asks three questions about the nodes.**
   - Which nodes need a new UI. A node needs one when its outcome is a screen or a flow that does not exist yet. A change to an existing screen does not count.
   - Which nodes other people build. Such a node is external: its entry has an `Owner` and the route `none`.
   - Which nodes end in a document (an RFC, a design doc, a decision record) and not in tickets.

   When the research is complete, offer a course as the Course part of [`HARNESS.md`](HARNESS.md) says.
3. **Step 3 always gives an atlas**, also for one node. The route of each node that is not external is `wayfinder`, so that each decision becomes a ticket.
4. **Hold the node checkpoint after step 4.** Build the checkpoint view as [`REPORT.md`](REPORT.md) says and open it for the user. Each card shows the control of its node: at first the `Control` of the project rule. Merge, split, or change the nodes and their control as the user says, and build the view again after each change. When the first node gets the control `navigator` and the non-negotiables and the reserved decisions are not settled, settle them now. Done when the user approved each card.
5. **Step 5 adds three parts to the atlas file**: a `## Charter` section and a `## People` section after Non-goals, and these fields in each node entry. Leave the `## Charter` section out when its two items are not settled, and the `## People` section when the initiative has no person.

   ```markdown
   ## Charter

   - **Non-negotiables**: <each constraint>
   - **Reserved decisions**: <each decision that the user keeps>
   ```

   ```markdown
   ## People

   - **<name>**: <what they decide> · <channel>
   ```

   ```markdown
   - **New UI**: yes | no
   - **Destination**: tickets | document (<its form: an RFC, a design doc, a decision record>)
   - **Owner**: <the person or the team that builds the node> (only for an external node)
   - **Repo**: <path> (only when the nodes are in more than one repo)
   ```
6. **In place of step 6, start the run.**
   1. Create the run directory, move the checkpoint view into it, and write `run.toml` there with only the `[control]` table of [`DRIVER.md`](DRIVER.md): one line for each node.
   2. Create the labels `navigator:unseen`, `navigator:parked`, `navigator:shape`, `navigator:waiting`, `navigator:draft`, and `navigator:charted` in the tracker.
   3. When the principles file of the product does not exist, ask the user for the principles of this product, write them one line each, and commit the file.
   4. Launch the driver as [`HARNESS.md`](HARNESS.md) says. Tell the user the thread name of the driver, and end the session.

## replan

One re-plan covers the whole initiative. Other waves can still have sessions in progress. Before you wait for a user decision, write `waiting` to `replanned` in the run directory. Remove it when you resume.

**With the target `charter <node>`**, do only this: grill the user for the non-negotiables and the reserved decisions as step 1 of the chart role says, add the `## Charter` section to the atlas file, commit and push, and do the wake step.

Run `atlas` in its Re-plan mode. Before you change a node, check `run.toml` and the signed waves. Leave unrelated sessions in progress. If a change invalidates work in progress or published work, keep its map, spec, split and tickets intact. Show the user the conflict and agree on how to handle that work before you apply the change. This rule also covers tickets that depend on the change.

1. **Step 1 has three more sources.** Collect the open `navigator:shape` tickets whose sessions have ended. Apply each recorded decision as it stands. Leave later decisions for the next pass. Each `wave-<n>/signed-off` file lists the published tickets of each node: a node is built when each of them is closed. Each line of the `built` file in the run directory names a node that the user said is built, and what changed: with an `unreadable` tracker, only this file tells that a node is built.

   **Check each dependency in step 2.** Compare the result of each build with the Needs of its successors. A blocked build stays `todo` unless the user confirms it is built. If it already provides what a successor needs, correct that edge and record the evidence. Keep every edge whose requirement is still open.

2. **Apply the decision tiers in step 4.** Each question that `atlas` gives to the user in this step goes through [`DECIDE.md`](DECIDE.md). For a reserved one, grill the user as `atlas` says, show each node that the answer changes as a card of the checkpoint view, and continue when the user approved each card. Record each decision that has no ticket on a new closed `wayfinder:grilling` ticket of the map of a node that it changes, so that the wave review shows it. When that node has no map, create the map: the `plan` role continues it.
3. **Release each shape ticket from step 1.** Remove the label `navigator:shape`. Then close the ticket, with the label `navigator:unseen` when [`DECIDE.md`](DECIDE.md) asks for it. Keep the ticket open when it has the label `navigator:parked`, or when the `Remaining` line that came with the shape label names work: the driver starts a ticket that is open with no label.
4. **Bring the maps in line with the atlas.** When a node has a new name, change the title of its map. When a node is gone, close its map and its open tickets. When an atlas change of this re-plan makes the decision of a closed ticket wrong, open that ticket again with a comment that states the change, and do steps 2 to 4 of the Change part of `DECIDE.md` for it. When an atlas change changes what a planned node needs or gives, delete `spec.md` and `split.md` of that node. Done when each map matches one node of the atlas, and no spec remains that was built on the old atlas.
5. **Step 5 prints no brief.** Commit and push, or close, as `atlas` says. Write `done` to `replanned` in the run directory, followed by one line `<old name> -> <new name>` for each rename. Do this even when the atlas did not change. Then do the wake step.

Ask the user only for a reserved decision or a conflict with work in progress or published work.
