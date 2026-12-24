# Checking a build before the person plays it

Read in phase 6, and only once a build exists: how the run looks at a build so that the person's look is spent on the game and not on its faults, and how what is found is written.
How the game is made to give a clip, a still of a named moment, a replay from one seed or a play at a person's pace is the making's matter: for a game built in Godot, [godot-game-production](/engineering/skills/godot-game-production/SKILL.md) "What a build check needs"; in another engine the same four things are a task for whoever builds.
Without them, this page's checks are done by playing, and the record says so.

## Against the build before

Record the same named moments, from the same seed, in the build before and in the new one, and set them side by side.
Write down every difference.
A difference nobody asked for is put back, however small: what had been settled and changed without a word is what a person notices first and trusts least.

## Three readings, apart

One reading finds one kind of fault, so the build is read three times, each with its own question, by three readers where the team has them.

| Reading | Looks for |
|---|---|
| Balance | A way of playing that always wins; an option nobody would pick |
| Faults | A stall; a contest that never ends; what happens when a thing is full; losing and trying again; going to a menu and back; **starting a second time** |
| The first ten minutes | How many new things appear in a minute; whether the screen says why the player lost |

## What is written against what happens

Every sentence the game shows that holds a number or names an effect (an ability's text, a tooltip, a window's figures) is run and measured.
The same seed is played with the thing on and with it off: the difference is what the sentence claims, and a thing that runs and changes nothing shows only this way.
Reading the code finds fewer of these than running it.

## Motion

Motion is judged moving, at the game's speed, and stepped frame by frame only where it looks wrong.
A still passes no motion.

## How a finding is written

- Each carries one tag: *fault* (to whoever builds, at once), *number* (gathered, and tuned in one pass by tuning.md, after the faults are fixed) or *screen or rule* (to whoever decides it, as a question).
- Each says whether it was measured or is a guess, and how to see it again: the seed, the named moment, the frame.
- What goes to whoever builds is two columns: what happens now, what should happen.
- What goes to the person who decides is shown, not described: for a choice between two or three ways, a picture of the options side by side at the same size and the same moment, one difference each, named A, B, C, with what does not change said in a line;
  for a new screen or control, a draft laid over a real frame of the game and never a diagram of boxes; for how motion feels, a short clip; for the core, the build itself, with three lines of what changed and one of what to look at.
- A pick is the picture and the words as shown: a condition added afterwards makes another picture.
  "Make it better" asks for what is wrong to be mended, not for something new.
  No answer leaves a thing as it is, even where the change would be easy to undo.
