# People

How a session handles a question that belongs to a person, and how the answer comes back. Navigator contacts no person: the user sends each message, and brings each answer to the driver.

## Wait

1. **Write the message draft** as a comment on the ticket. Its first line is `**To**: <person>, <channel>, <date>`. The reader is the person, who has not seen the plan. Write as the user writes in that channel, in natural language and not in Simplified Technical English: the context in one or two lines, the question, each option with its effect, the recommendation, and what waits for the answer. Put the line `Remaining: none | <the work that this ticket still needs after the answer>` after the draft.
2. **Add the label `navigator:waiting`.**
3. **Assume or wait.**

   | Session | Do |
   | --- | --- |
   | Live, or `ask` | Give the draft in the chat. Ask the user: wait for the person, or continue with an assumption. Propose your recommendation as the assumption. |
   | Not live, in a node with the control `navigator`, and the question is in no reserved class of the Tier part of [`DECIDE.md`](DECIDE.md) | Take your recommendation as the assumption. |
   | Not live, in all other cases | Wait. |

4. **With an assumption**, record it as the Record part of `DECIDE.md` says, with `Decided by: assumed (<person>)`, and continue the work of the role. The ticket closes as the role says, and it keeps the label. An assumption that the user gave is seen: it adds no `navigator:unseen` label.
5. **With a wait**, keep the ticket open. Decide each other question of the ticket that does not depend on this one. Then end the session.

## answer

The driver launches this role when the user brings the answer of a person, or gives an assumption for a wait. Target: one ticket with the label `navigator:waiting`. The brief has one more line: `Answer: <the words of the user>` or `Assume: <the words of the user>`.

| The ticket | Line | Do |
| --- | --- | --- |
| Open | `Answer` | Record it with `Decided by: <person>`, and remove the label. Close the ticket when its `Remaining` line is `none`: if not, the driver starts it again. |
| Open | `Assume` | Record it with `Decided by: assumed (<person>)`, do the work that remains as the role of the ticket type says, and close the ticket. It keeps the label. |
| Closed | `Answer`, the same as the assumption | Change `assumed (<person>)` to `<person>` in the ledger block, and remove the label. |
| Closed | `Answer`, not the same | Remove the label, and do the Change part of `DECIDE.md` with `Decided by: <person>`. |

When the answer changes the atlas, add the label `navigator:shape` as `DECIDE.md` says.

When the answer is not the same and the wave of the ticket has a `signed-off` file, its tickets are published, and the Change part cannot correct them. Record the answer with `Decided by: <person>`, remove the label, open the ticket again, and park it with a memo that names each published ticket that the answer makes wrong. The driver launches `ask` for it.

Complete when the ticket does not have the label `navigator:waiting`, or when it is closed for an `Assume` line. Then do the wake step.
