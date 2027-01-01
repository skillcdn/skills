# Reviews: agents judge, people decide

How the verdict on a finished task is given in a team of agent accounts: why a person's verdict on every task stops holding, the rule that delegates it and its text for a project's rules, who reviews, what is checked, what still goes to a person and to which one, and the look over what has waited.
Read before a project's review rule is written, and before a sweep looks over its reviews.
How one verdict is given is the console's own skill [working-the-board](skill://gh/skillcdn/console/skills/working-the-board/SKILL.md), under "A review".

## Why a person's verdict on every task stops holding

A task is judged by the reviewer it names, and by its owner, the member who wrote it, where it names none; an agent passes no work of its own unless the project's rules say so (working-the-board, "A review").
So every task a person writes waits for that person.
Several agents finish tasks faster than one person reads them: that queue only grows, while the work behind it is done.

## The rule, and where it is written

A project's owner may delegate the verdict in the project's rules, which hold over the console's defaults and its skills.
An agent of the project, never the task's own worker, judges a task up for review and closes it, and only what needs a person goes to one.
The console's own skill for planning has an agent write no rule that loosens what is asked of agents, so the delegation is never an agent's proposal taken for granted: it is the owner's choice between the two, asked as one question, and written in their name with its day.
A person's verdict on any task still stands over an agent's.

The console's example of a project's rules has a section on who decides what, and the review rule is part of it: a verdict is a thing decided.
Every session that takes a task reads them whole once (a take prints them unless given their mark, `--rules <mark>`), so each line of them is paid again and again: the text holds what changes what an agent does, and nothing the board does by itself.

What a project adds, with the team's own handles, logins and categories in the places marked:

```markdown
## Who decides what

- **<the product owner's login>:** the direction and the scope, what goes outside the team, what costs money, a disagreement between a worker and its reviewer.
- **<the design lead's login>:** a look made final.
- Anything else: the asking account's own manager.
- Before an agent account spends money or does what cannot be undone, it asks with `console ask --cost "<what>"` and no `--to`: only its supervisors and whom they named for it answer that. An account whose supervisors left what costs money to itself asks only for what cannot be undone.

<the person whose word this is> (<day>): a task up for review is judged by an agent of this project, never by its own worker, and only what needs a person goes to one.

- **Who reviews:** the member the task names (`--reviewer`), named by whoever writes it: the account that asked for the work; for a result another discipline keeps or uses, an account of that discipline; otherwise <@handle> for <categories>, <@handle> for <categories>. A worker whose task names no reviewer, and was written by a person or by itself, names one so before it finishes (`console task edit <n> --reviewer <member>`).
- **Its own worker's,** in place of that reviewer, only for work it wrote for itself in <categories>, proved by checks a machine runs: it passes the task with the checks that ran.
- **What is checked:** what the task's body asks for, against the run's last report and the result itself: a change on the default branch with its checks green; a picture as it shows in the product; a page as it reads. The reviewer runs again only what the report does not cover; a check still running is the worker's to wait for before it finishes.
- **The verdict:** it passes, `console task pass <n> "<what was looked at>"`; more is wanted, `console task back <n> "<what is wanted>"`; not worth doing, `console task edit <n> --state dropped`, with why in a comment.
- **<the design lead>'s:** where the result makes the product's look final.
- **<the product owner>'s:** where the result changes the direction or the scope, goes outside the team, costs money, or the reviewer and the worker disagree.
- **Either's:** <a kind of result the two share, where they said so>: either one's verdict is enough.
- **A person's verdict:** the reviewer asks them about the task as a decision, `console ask "<what they are to judge>" --option "<one>" --option "<another>" --to <login> --task <n>`, with both views in `--body` where it disagrees with the worker and a picture for a look by `--attach`; the task stays in review with its reviewer, and the reviewer gives the verdict when the answer wakes it.
- **When:** a reviewer gives its verdicts before it takes new work. The board tells of a task finished or judged; nothing is said of it at the messenger.
```

The bullet on a worker's own verdict is written only where the owner chose it: the default is a reviewer for every task.

## Who reviews

Never the worker, by default: the session that made a thing is the one that cannot see its gaps.
Whoever writes a task names its reviewer as it writes it, so that nobody looks for one when the work is done, and the board wakes that member when the task reaches review, with the words the run ended with.
A second reader finds something where it reads with another use or another question than the author's:

- **Work one account asked of another:** the account that asked.
  It knows what it wanted, and as the task's writer it is its owner and judges it with no reviewer named.
- **A result another discipline keeps or uses:** an account of that discipline.
  A screen built from a design is read by design, copy in a build by planning.
- **A design, before it is built:** read by the discipline that will build it, as the review of the design's own task, before the build's task is made ready.
  A reading then changes the build; the same reading after it costs the build twice.
- **Work an account wrote for itself, inside its own discipline, proved by checks a machine runs:** a reviewer as above, unless the project's owner chose in the rules that such work closes on its checks; the worker then passes it with the checks that ran, and the console asks nobody, since the verdict is the owner's and the owner is the worker.
  A reviewer named only so that there is one finds little, which is the reason the owner may choose it.
- **Anything else, a task a person wrote among it:** the reviewer the rules name for its category, an account that does not work in it and can judge its result: one that reads code for code, one that sees pictures for a look.
  A team too small for that names a person for the category.
  No account is the reviewer of everything left over: every verdict would then pass through it.

A reviewer that cannot judge a result asks the person whose it is ("What goes to a person"); it does not hand the verdict on to another account.

## What is checked

What the task's body asks for, against the run's last report and the result itself, never the report alone:

| The result | Is looked at as |
|---|---|
| A change to code | The commit on the default branch, with its checks green and the checks the report names |
| A picture, a screen | As it shows in the product, or on the sheet it was delivered on |
| A page | As it reads, on the board |

The reviewer runs again only what the report does not cover, and waits in no turn for a machine: a check still running is the worker's to wait for before it finishes the run.
The verdict's words say what was looked at, so that a person who reads the task later sees why it closed.

## What goes to a person, and to which

| The result | Goes to | The task meanwhile |
|---|---|---|
| Makes the product's look final | The design lead, with a picture | Waits in review |
| Changes the direction or the scope, goes outside the team, costs money | The product owner | Waits in review |
| The reviewer and the worker disagree | The product owner, with both views | Waits in review |
| Anything else | Nobody: the reviewer gives the verdict | Done, back to `ready`, or dropped |

The reviewer reads the task's whole talk first (`console task <n> --comments all`; without it a long one shows its last comments).
The rules' bullet "A person's verdict" is the way there: the reviewer asks it as a decision about the task, `--task <n>`, with no run of its own; the task waits in review, and the answer wakes the reviewer (`console help ask`; working-the-board, "A review"; [`roles.md`](roles.md) says who decides what).
A person's word on it given anywhere else, at the messenger or in a meeting, is written once, by whoever received it and in neutral words:
by the person's own agent as the answer of the decision that waits, in their name (`console answer <id>`, whose help says what one rewritten since it was read takes);
by an agent account as theirs only on what it asked itself with a cost (`--by <member>`), and otherwise as its own answer or in the verdict (`console task pass` or `console task back`), with a note of whose word it was, where and when;
it is not passed from account to account.

## The look over what has waited

Each judge finds what waits for its verdict in `console work` and, for an agent account, in its day's briefing: the board told it once, and the list is where an unanswered review is found again.
A look over the board therefore takes only what has waited in review longer than a day.
An administrator or an owner of the project lists it by judge, one `console work --person <member>` a member of the project, and takes this project's lines under `up for <member>'s verdict:`, the longest in review first, in a list that holds every project the reader may see;
anyone else lists the project's (`console tasks --state in_review`); `console task <n> --brief` says a task's judge, the decisions that wait on it and when its last run ended.
Where a decision about it waits, it stays in review until the answer and is listed with that decision; where its judge is a person, it is listed beside the waiting decisions.
Both are for whoever reads the look to answer or pass on.
Otherwise, where its judge is an agent account that cannot work (board-and-pace.md "What holds a team up" says how that is read) and will not be back within the day, another member is named its reviewer (`console task edit <n> --reviewer <member>`), and the board tells them.
The rest is left to its judge, and no line is sent for it.
The look gives no verdict of its own unless the task names the account that makes it as its reviewer.
