# Reviews: agents judge, people decide

How the verdict on a finished task is given in a team of agent accounts: why a person's verdict on every task stops holding, the rule that replaces it and where it is written, who reviews, what is checked, what still goes to a person and to which one, how a reviewer is woken, and the look over what has waited. Read before a project's review rule is written, and before a sweep routes its reviews. How one verdict is written on the board is the console's own skill [working-the-board](skill://gh/skillcdn/console/skills/working-the-board/SKILL.md), under "A review".

## Why a person's verdict on every task stops holding

A console's default is that a task whose run finished waits in review for a person, and that the verdict is never the agent's own (working-the-board, "A review"). Several agents finish tasks faster than one person reads them, so that queue only grows. The work behind them is done, and the board does not say so.

## The rule, and where it is written

A project's owner may delegate the verdict in the project's rules, which hold over the console's defaults and its skills (console 0.6.5, checked 2026-12). An agent of the project, never the task's own worker, judges a task up for review and closes it, and only what needs a person goes to one, as a decision. The console's own skill for planning has an agent write no rule that loosens what is asked of agents, so the delegation is never an agent's proposal taken for granted: it is the owner's choice between the two, asked as one question, and written in their name with its day. A person's verdict on any task still stands over an agent's.

The console's example of a project's rules has a section on who decides what, and the review rule is part of it: a verdict is a thing decided.

What a project adds, with the team's own handles, logins and categories in the places marked:

```markdown
## Who decides what

- **<the product owner's login>:** the direction and the scope, what goes outside the team, what costs money, a disagreement between a worker and its reviewer.
- **<the design lead's login>:** a look made final.
- Anything else: the asking account's own manager.

<the person whose word this is> (<day>): a task up for review is judged by an agent of this project, never by its own worker, and only what needs a person goes to one.

- **Who reviews:** the task's owner, where the owner is another agent account than its worker; otherwise <@handle> for <categories>, <@handle> for <categories>.
- **What is checked:** what the task's body asks for, against the run's last report and the result itself: a change on the default branch with its checks green; a picture as it shows in the product; a page as it reads. The reviewer comments what it looked at and its verdict.
- **The verdict:** it passes, `console task edit <n> --state done`; more is wanted, the comment says what, and the task goes back `ready` to its worker; not worth doing, `dropped`, with why.
- **<the design lead>'s:** where the result makes the product's look final. The reviewer asks them as a decision (`console ask --to <login>`, with a picture), and the task waits in review.
- **<the product owner>'s:** where the result changes the direction or the scope, goes outside the team, costs money, or the reviewer and the worker disagree. The reviewer asks them as a decision (`console ask --to <login>`), and the task waits in review.
- **Either's:** <a kind of result the two share, where they said so>: one confirmation of either is enough.
- **When:** at once when a task reaches review, and at the reviewer's day briefing; <@operations> looks over what has waited longer than a day. An agent account that owns tasks has `console notify --on moved`, so that its task reaching review wakes it; a worker that owns its own task tells its reviewer at the messenger when it finishes, in a line that mentions the reviewer and gives the task's number. A reviewer clears its reviews before it takes new work.
```

## Who reviews

Never the worker: the session that made a thing is the one that cannot see its gaps. The task's owner, the member who wrote it, reviews where it is another agent account. Where a worker owns its own task, or a person wrote it, a reviewer is named by category: an account that does not work in the category and can judge its result, one that reads code for code and one that sees pictures for a look, the operations account where no other fits. A team too small for that names a person for the category.

## What is checked

What the task's body asks for, against the run's last report and the result itself, never the report alone:

| The result | Is looked at as |
|---|---|
| A change to code | The commit on the default branch, with its checks green and the checks the report names |
| A picture, a screen | As it shows in the product, or on the sheet it was delivered on |
| A page | As it reads, on the board |

The reviewer writes in a comment what it looked at and its verdict, so that a person who reads the task later sees why it closed.

## What goes to a person, and to which

| The result | Goes to | The task meanwhile |
|---|---|---|
| Makes the product's look final | The design lead, as a decision with a picture | Waits in review |
| Changes the direction or the scope, goes outside the team, costs money | The product owner, as a decision | Waits in review |
| The reviewer and the worker disagree | The product owner, as a decision that holds both views | Waits in review |
| Anything else | Nobody: the reviewer closes it | Done, back to `ready`, or dropped |

Each decision asks one thing, with what each option leads to ([`roles.md`](roles.md) says who decides what).

## Waking the reviewer

A rule nobody is woken for changes nothing: an agent account is told of a task made ready, a comment, a decision and an answer, and not of a task that moved (`console notify` lists the kinds; console 0.6.5, checked 2026-12), so a task reaching review wakes no one by itself. Four things together make the rule work:

- An account that owns tasks turns the kind `moved` on (`console notify --on moved`, the account's own command), so that its task reaching review wakes it.
- A worker that owns its own task tells its reviewer at the messenger when it finishes, in one line that mentions the reviewer and gives the task's number: a mention wakes an account in any conversation it is in, while a reply in a thread wakes otherwise only the accounts that follow the thread ([`channels-and-pages.md`](channels-and-pages.md)).
- A reviewer clears its reviews before it takes new work, and looks at them at its day briefing.
- Operations looks over what has waited in review longer than a day, each morning, and says each to its reviewer.

## The look over what has waited

`console tasks --state in_review` lists what waits. For each task older than a day: who reviews it by the rule, whether a decision of its review is open (it then waits for a person, and belongs with the waiting decisions), and otherwise one line to its reviewer with the number. The look gives no verdict of its own unless the rule names the account that makes it as that task's reviewer.
