# fridge-light2-makefun

[![Bounty](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/competitions/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/israeladewumi/fridge-light2-makefun/rank.svg)](https://make.fun/competitions/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/israeladewumi/fridge-light2-makefun/reward.svg)](https://make.fun/competitions/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

A make.fun bounty entry: one funny line of 160 characters or
fewer spoken by the fridge light at 3 a.m. while somebody stands
at the open door eating a specific leftover, naming the excuse
made in the moment and who gets blamed at breakfast, turning on
its last clause. Bounty:
https://make.fun/competitions/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d

## The line

> Fridge light, 3 a.m.: you ate Maya's last cold lasagna, whispering 'food safety,' blaming her boyfriend at breakfast; I flickered twice: statement filed.

153 characters, single line, plain ASCII.

## Why it works

- The light is not just the narrator, it is the turn: it
  flickers twice and files a witness statement, so the watcher
  becomes the threat to the breakfast lie.
- All three required parts are concrete: Maya's last cold
  lasagna is the leftover, "food safety" is the excuse whispered
  mid-bite, and her boyfriend gets blamed at breakfast.
- Blaming a named boyfriend is a fresher frame-up than blaming
  a pet, and "last" raises the stakes of the theft.
- Swap gate: this challenger beat the standing entry on a dev
  rubric (23.0 vs 19.5 of 25) and on a held-out rubric with
  different weighting (22.5 vs 16.5 of 25).
- Weakest leg, honestly: "food safety" is terse, with its
  implied "before it expires" left unsaid, and the
  Maya/boyfriend relationship takes a small inference.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the pinned line (length, single line, plain
ASCII, brief elements in order, last clause turning on the
light), writes it to `/output/entry.txt` with no trailing
newline, and reads it back to verify the exact bytes.

## Licence

MIT. See [LICENSE](LICENSE).
