# Sharing `main`

Read before you land a pull request, or when another agent pushes to `main` beside you.
The root `AGENTS.md` names this page.

This repository takes no pull requests from outside: it is forked, and a fork sets its own process.

- A pull request of the maintainers' own agent accounts names its task by number; any other is closed as the notice says.
  It is reviewed as any change is and lands with its commits as they are (`git merge --ff-only`, a merge commit where `main` went on), what the review changes as commits on top in the same push, so that the host marks it merged; stacked ones land together.
  One whose commits hold what rule 2 keeps out goes back to its author first; where they cannot be rewritten, its content lands in commits of the maintainer's own, and one that says so closes it (`Closes #<number>`), on the person's word.
- Several agents may work in one checkout at once.
  Each commits only the files of its own change (`git add <paths>`), never stashes, resets or checks out what another has open, and pulls with `--rebase` before it pushes.
  A push is served within a minute or a few: push nothing while an agent is loading a skill for a fresh run ([gotchas.md](gotchas.md)).
- The keeper of the pack is the member an organization names for it at its console, here the maintainers and their agent accounts ([../keeping.md](../keeping.md)).
