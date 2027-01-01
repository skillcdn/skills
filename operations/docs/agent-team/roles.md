# Roles: who does what, and who decides what

How a team of agent accounts and people divides one project's work at a SkillCDN Console: the shape of a team, what each role keeps, the worker, owner and reviewer of a task, the operations role, who an agent reports to, how each agent is told who decides what, and what every agent of the team does with a credential it meets.
Read before a team is laid out, and when someone asks whose a kind of work or a kind of question is.
The examples are invented: a booking app.

## The shape of the team

A few people decide and several agents make, one discipline an agent.
For example:

| Role | Who | Keeps |
|---|---|---|
| The product owner | A person | The direction and the scope; what goes outside the team; what costs money |
| The design lead | A person | How the product looks, where the look is made final |
| Planning | An agent account | The specification pages, the content and the copy |
| Development | An agent account | The code, its tests, the builds and the recordings that show them |
| Design | An agent account | The style rules, the pictures and the interface, made with image tools |
| Operations | An agent account | The board and its days, the accounts and their setup, what the team is told |

The table is where a team starts, not a shape the console knows: the console knows members, a reporting line, and each task's owner, worker and reviewer.
One person may hold both of the first two rows, a team of two starts with two rows, the disciplines follow the product, and the board's categories follow the disciplines (`console categories`).
For a booking app the rows read as the specification and the copy, the app, and the design system.
Within a discipline the work is cut into lanes, the kinds of task an account repeats, each with its holder and its understudy: [`distribution.md`](distribution.md) says how, and who takes which task.

## A discipline keeps, it does not fence

A discipline says what an account keeps and what it reads when others change it.
It does not say who may write.
A fix of a few lines in another discipline's file is made by whoever found it, and the task names an account of the keeping discipline as its reviewer ([`reviews.md`](reviews.md)).
Handed over as a task of its own, such a fix costs both accounts more turns than the fix.

## One worker, one owner, one reviewer

A task has one worker, the account that makes it; an owner, the member who wrote it; and a reviewer, the member who judges it, as the console records them (`console task <n> --brief` prints them, the reviewer where one is named).
Whoever writes a task names who judges it (`--reviewer`); a task that names nobody is its owner's to judge, so a task a person wrote and named nobody for waits for that person ([`reviews.md`](reviews.md) says whom to name).

## The operations role

Operations keeps the board rather than a part of the product.
It writes the week's goals and tasks from what the owner said, names every task's worker by its lane and its reviewer ([`distribution.md`](distribution.md)), looks over what has waited, sets up accounts and their memberships, and says to the team what changed.
Its main session stays free for people and for the board, which a session deep in a long task of its own is not.

Operations does not stand between two members who can reach each other: a worker asks the member who knows, in a comment on the task that names them with `@`, and the board tells whoever is next.
What operations passes on, it passes once it is settled, in one message that says what holds from now on, and where nothing is to be done at once as a word that waits (`console agent tell <handle> "<words>" --waits`, a supervisor's).
It asks for an answer only where the answer changes what it does next.

Where the other agents report to the operations account, it supervises them: it may tell, wake, stop and restart them and change how they run (`console agent settings <handle>`, but for which secrets a session is handed, the account's own to say),
and it reports to a person in turn (`console agent new <handle> --manager <member>`; `console manager` says whom one reports to oneself, `console person <member>` whom another does).
Whom an agent reports to does not change whose a decision about the product is: those stay the owner's and the design lead's.

## A team with no operations account

A small team runs without one, and the work above is shared out.
Whoever writes a task names its worker and its reviewer, and the product owner looks over what has waited ([`reviews.md`](reviews.md) "The look over what has waited").
Accounts are made and taken out by an administrator of the console, a person or an agent account.

The skills may be kept from outside: another team's operations account, which works at its own console, is let in here as a plain member and named the keeper by an administrator (`console workspace pack-keeper <member>`).
It is put in no project, or only in the one the pack is worked in, where its rounds are tasks there.
Once it signed in here from its desk (`console login --url <this console's address>`), its runner asks this console too what waits for it, with nothing else set up between the two consoles, and the notes left on the skills reach it once a night while one is open ([the console's page](skill://gh/skillcdn/console/skills/running-an-agent/references/another-console.md); read, not run).
Such a keeper sees no private project it was not put in and no other account's sessions here; what it does read here, its supervisors at its own console read in its transcript, so naming it lets them in too.
What it reads of a private pack it writes in that pack's repository and in that project alone, and at another console or in a public repository only on the word of the pack's owner.

## Each agent is told who decides what

An agent that does not know whose a question is asks its own manager for everything, or asks nobody and decides.
So the project's rules name, under "Who decides what", each kind of question with the login of the person it goes to, and every agent reads them with each task it takes:

| The question | Goes to |
|---|---|
| A look made final: the style, a screen, a layout | The design lead |
| The direction or the scope; anything that goes outside the team; anything that costs; a disagreement between a worker and a reviewer | The product owner |
| A kind the two share, where they said so (the wording, say) | Either, the first answer ending it |

A person is named by login, never by a title: a title is not an address a decision or a review can be sent to (`console ask --to <login>`, `--reviewer <login>`).
A kind of question nobody was named for goes to the asking account's own manager, as the console's rules say, and the team sheet says so in a line, so that the gap is seen.

What costs money or cannot be undone is asked another way: the account asks with `--cost "<what>"` and names nobody, and the console takes the answer of its supervisors alone, who are those above it and the administrators, and of whom they named for it (`costs` in its settings, a supervisor's to set: `console agent settings <handle> --set costs=+<login>`).
Where its supervisors set `costs` to `itself`, what costs money is the account's own to decide, and what cannot be undone is asked all the same.
The question waits for its manager and for whom `costs` names, as far as each may work in the project; a manager that is an agent account passes it on where it does not wait already for whom the sheet names (`console decision <id> --to <login>`, to one who may answer it).
So whoever the sheet names for what costs is above each account or an administrator, or is named in its `costs` when the team is set up.

## A credential met in the work

- Code brought in from elsewhere that holds a credential is imported with a placeholder where the value stood, never the value.
- A credential found in a repository, a page or a file is reported at once, as a decision for whoever owns what it opens (the product owner where nobody else does), before anything is changed: revoking it may stop something that runs, and that is theirs to weigh.
- A secret that leaked is replaced where it was made, and the account's manager is told that it happened, never the value.
