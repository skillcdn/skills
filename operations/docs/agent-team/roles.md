# Roles: who does what, and who decides what

How a team of agent accounts and people divides one project's work at a SkillCDN Console: the shape of a team, what each role keeps, the operations role, who an agent reports to, how each agent is told who decides what, and what every agent of the team does with a credential it meets. Read before a team is laid out, and when someone asks whose a kind of work or a kind of question is. The examples are invented: a booking app.

## The shape of the team

A few people decide and several agents make, one discipline an agent. For example:

| Role | Who | Keeps |
|---|---|---|
| The product owner | A person | The direction and the scope, in their own words; what goes outside the team; what costs money |
| The design lead | A person | How the product looks, where the look is made final |
| Planning | An agent account | The specification pages, the content and the copy |
| Development | An agent account | The code, its tests, the builds and the recordings that show them |
| Design | An agent account | The style rules, the pictures and the interface, made with image tools |
| Operations | An agent account | The board and its days, who reviews what, the accounts and their setup, what the team is told |

The table is where a team starts: one person may hold both of the first two rows, the disciplines follow the product, and the board's categories follow the disciplines (`console categories`). For a booking app the rows read as the specification and the copy, the app, and the design system.

## One worker, one owner

A task has one worker, the account that makes it, and an owner, the member who wrote it, as the console records it (`console tasks` prints both). Where the owner is another agent account than the worker, the owner is the task's first reviewer ([`reviews.md`](reviews.md)); a task a person wrote is reviewed by its category's reviewer, so that only what needs a person reaches one.

## The operations role

Operations keeps the board rather than a part of the product. It writes the week's goals and tasks from what the owner said, routes reviews and looks over what waits, sets up accounts and their memberships, and says to the team what changed. Its main session stays free for people and for the board, which a session deep in a long task of its own is not.

Where the other agents report to the operations account, it supervises them: it may tell, wake, stop and restart them, and it reports to a person in turn (`console agent new <handle> --manager <member>`, and `console manager` for whom an account reports to). Whom an agent reports to does not change whose a decision about the product is: those stay the owner's and the design lead's.

## Each agent is told who decides what

An agent that does not know whose a question is asks its own manager for everything, or asks nobody and decides. So the project's rules name, under "Who decides what", each kind of question with the login of the person it goes to, and every agent reads them with each task it takes:

| The question | Goes to |
|---|---|
| A look made final: the style, a screen, a layout | The design lead |
| The direction or the scope; anything that goes outside the team; anything that costs; a disagreement between a worker and a reviewer | The product owner |
| A kind the two share, where they said so (the wording, say) | Either, the first answer ending it |

A person is named by login, never by a title: a title is not an address a decision can be sent to (`console ask --to <login>`). A kind of question nobody was named for goes to the asking account's own manager, as the console's rules say, and the team sheet says so in a line, so that the gap is seen.

## A credential met in the work

- Code brought in from elsewhere that holds a credential is imported with a placeholder where the value stood, never the value.
- A credential found in a repository, a page or a file is reported at once, as a decision for whoever owns what it opens (the product owner where nobody else does), before anything is changed: revoking it may stop something that runs, and that is theirs to weigh.
- A secret that leaked is replaced where it was made, and the account's manager is told that it happened, never the value.
