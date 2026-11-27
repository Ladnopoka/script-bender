# script-bender improvement log

Source of truth: github.com/Ladnopoka/script-bender. Maintainer: edit the repo, push, then copy the files into
the personal skills folder so both stay identical.

- 2026-11-27: v1. Jev's own write-up of script bending (learned from Tim Danilov), built from how video 001 of the
  computer-science channel was made (beat sheet → bend map → write → fact-check). Holds no Art of YouTube course
  material. `scripts/get_transcript.py` (youtube-transcript-api, or a pasted YouTube transcript via `--file`) and
  `scripts/overlap_check.py` (shared 6+ word runs; fails on any 8+ run or >3% share), both tested on
  W49G8vPCQQQ: the source runs ~195 wpm, not the 155 we had assumed. Made for AI Leveling Guild Quest 3.
- 2026-11-27: First fresh-clone test as a new member (idea only: Terraria hardcore, no source; ~25 web calls; source
  Gungnir "purified my ENTIRE WORLD", story from Wild lmao's 30x run; 0.0% overlap, 2,860 vs 3,106 words). Fixed:
  "no personal story" route (third-person documented run, or go do it), web search can't search YouTube + vidIQ
  48-upload limit, source inside vs outside the niche, bend map + word-target table live in skeleton.md, per-beat
  word targets (drafts ran 20-35% short), overlap check also against the fact/story video, single primary source
  allowed for events (📼), Fandom 402 → wiki.gg. README: install only in the skills folder.
