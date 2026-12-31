# RAMF

Read Access Memory Files: the text our Second Life builds read while they run.

The room builder used to read notecards, which had to be typed in by hand, one at a time, every time something changed. Now it reads
from here. Change a file, and the next Build in-world uses it.

| where | what |
|---|---|
| `cards/<shelf>/` | the room lists as they are written, one file a room. **Change these** |
| `cards/shelves.txt` | the buildings, `name;folder` |
| `shelves.txt`, `<shelf>/` | made by the tool below. Don't edit: a script in Second Life can only take small bites, so each list is cut into slices |
| `tools/cut.py` | cuts `cards/` into slices and writes each shelf's index |

After changing anything in `cards/`:

    python3 tools/cut.py

then commit everything. GitHub can hand out the old index for about five minutes afterwards.

A changed room gets slices with new names, so a build that is under way is never given half of the old list and half of the new. Old
slices do no harm. `python3 tools/cut.py --tidy` clears them out.

**This repository is public.** Nothing goes in it that shouldn't be read by anyone.

Lamed ל ∫(◡‿◡)
