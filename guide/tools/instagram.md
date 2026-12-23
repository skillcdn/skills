# Instagram skills

How the skills that work on Instagram are written and kept in step, for authors.
What they share at run time is the document set [`docs/instagram/`](../../docs/instagram/README.md), which agents read; this page says what goes there, what stays in a skill, and how the family is tested.
The set's skills are the card-news format study, which reads the site signed out, and the post scheduling, which books and confirms posts in a session signed in to the account.

## The tool is a website

There is no MCP server and no account to connect: a skill's Requirements name capabilities, never a product's tool names.

**Reading** is done signed out: the pages a visitor without an account sees, with a browser the agent drives or a headless browser a script of the run's own drives.
The site is not reachable from every host (a chat assistant's sandbox was refused, 2026-10): the browser set's `walls.md` holds how that is recognized and the ways around it in their order, this set what still reads the site and where else an account publishes the same posts, and each skill its own alternatives in that order, each with its method and what the result then lacks.
The browser itself has its own set and page, `docs/browser/` and [`browser.md`](browser.md); this family's set keeps what Instagram does.

**Posting** is done in the site's own web interface, in a browser the agent drives that is signed in to the account, by the person or by an agent account that holds the sign-in; what that browser must do and who signs in are `signed-in.md`'s.
It is the one route the posting skill writes.
A headless browser a script of the run launches keeps no session and is not the route, so without a browser that is or can be signed in the skill stops and asks a person.

How a statement about the site is written (the day it was checked with the way to find the value again, a control named by what it does and where it sits) is the set's README's, "How these pages are written".

## What is shared and what stays in the skill

| In `docs/instagram/` | In the skill |
|---|---|
| `signed-out.md`: what a signed-out visitor sees, the routes, the sign-in prompt in each layout, the viewport, the documented sizes | Which accounts and posts are read, the page budget, the checkpoint |
| `posts.md`: the post object and its keys, the date and the slide count, stepping a carousel at each ratio, reading a slide, a video post, the caption | What is measured on a slide and how, what a row of the log records, what the delivery holds (the format study's `reading-posts.md`) |
| `signed-in.md`: whose session it is, who signs in and how a secret stays out, what the browser must do, the screens that stop the work, the pace and what read as automation | Which posts are booked and on whose word, the schedule's checkpoint, what "go ahead" skips |
| `creating-posts.md`: the create dialog's steps, the crop's preset ratio, a video's cover, pasting the caption, the schedule switch and its time fields | How slots are given out, the order of the posts, the gate a post passes before it is booked |
| `scheduled-posts.md`: the scheduled list, reading a booking back, changing and deleting a booking, a post that went live | What is written to the post's record and the ledger, the filing of a live post, the verdicts |

The test for a sentence: would the next skill that works on Instagram meet it too?
Then it belongs in the set.
The set sits at the root because its skills are of two areas: the format study in `design/` and the post scheduling in `marketing/`; its included pages travel with every mount, and a plugin lacks the set.
The study includes `signed-out.md` and the scheduling `signed-in.md`, and each links the pages only a phase reads (the indexer's check prints each skill's includes); a change to an included page changes the served digest of the skill that includes it, as a manifest change does.
The records the posting skill writes (a post's `post.json`, the ledger) are the card-news set's, `docs/card-news/account.md`, not this one's.

## Testing

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); what this one adds follows.

A reading skill is run from a fresh session with the browser the host has, as [browser.md](browser.md) "Testing" says.
The posting skill needs an account whose owner is at the browser and lets a test post be booked: a fresh session books one post for a time far enough ahead to be deleted before it goes out, reads it back, changes its time and deletes it, on the owner's word at each step; a run to a live post is made only with a post the owner wants published.
A change to a page of the set is read against every skill that includes or links it before it is pushed.
