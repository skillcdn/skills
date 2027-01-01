# A deployment's own directory: a pack with no git host

For a pack published to a deployment's own directory (`local/<owner>/<name>`) in place of a repository a git host serves.
Read as soon as a run is known to be such a one; the phases of the skill go on as written, with what this page changes.

## What is needed

A working folder, the `skillcdn` command (0.7.0 or newer), and a token that may publish at the address.
The user gives the token in the environment (`SKILLCDN_URL`, `SKILLCDN_TOKEN`) or keeps it with `skillcdn login --url <origin> <address> --publish`, never in the conversation, the pack or a note.
The question of where the documents go asks for the deployment's origin and the pack's address.
Without a working folder, stop and offer to make one.

## Who reads the pack

The pack is private where its own setting, its owner's or the deployment's default says so, and a setting is the operator's or an administrator's to make: making it private is asking one of them to.
A private one is read with the token that publishes, or one the operator, the person's account page or `skillcdn login --url <origin> <address>` gives.
Say so in the next message, so that the user knows how their agents will reach the pack.

## The working folder stands for the checkout

- Git, Git LFS and the commit apply only where the folder is a git repository.
  The directory takes no Git LFS, and a file only up to the size the deployment sets: an original over it stays out with the user's word, named at the layout checkpoint.
- The working folder is the pack's original, since the deployment keeps only what was published: the layout plan names where it stays (a folder that is not wiped; a local git repository where git is at hand).
  With none, or where someone else published since, `skillcdn pull <address> <empty folder>` fetches the tree in place first, the hidden profiles and records with it.

## The publish, in place of the commit and the push

With the user's word: `skillcdn publish <folder> <address> --wait`, which checks the folder again and returns once the new tree is served.
Its answer (the commit, the version, what changes for agents) is shown as it is; a refusal changed nothing and names what to mend.
The delivery adds the publish's version, and that the operator or an administrator puts an earlier one back (`skillcdn versions <address>` lists them).
