---
name: script-bender
description: Script-bend a YouTube video. Takes a video that already went viral, strips its script down to the skeleton (hook, beats, open loops, rehooks, stakes, ending), puts your own idea on that skeleton and writes the full script, then checks it for copied lines, facts and AI tells. Use for "script bend", "bend this script", "write my script", "script for my first video", "/script-bender <video> <idea>".
---

# Script Bender

Niche bending decides what your channel is about. Script bending decides what each video says.
A script that went viral is two things glued together: the **idea** (what it's about) and the **skeleton**
(the order things happen in, and why the viewer keeps watching). The skeleton is the proven part. Strip it out
of a viral script, put your own idea on it, and you get a video built on something that already held millions
of people, without copying a single sentence.

Method by Jev (AI Leveling Guild), learned from Tim Danilov. Worked example: `examples.md`.

## Ground rules (never break these)
- **Copy the skeleton, never the words.** No sentence, joke, story or line from the source goes in the new
  script. `scripts/overlap_check.py` proves it (step 7). Stock transitions ("and that brings us to") are fine
  in small doses.
- **No invented stories.** Where the source tells a personal story, the user supplies a true one or you write a
  `[YOUR STORY: what kind of story fits here]` slot, or swap it for a second-person line ("If you've ever...").
  Never make up a grandmother, a client, a "a viewer emailed me".
- **No invented facts.** Every number, date, name and claim comes from a source you actually opened, and goes
  in `fact-check.md` with links. If you can't confirm it, cut it or mark it.
- The transcript is someone else's work: keep it for private study, never publish it or commit it to a public repo.
- Titles: no `**`, no em dashes. No income or view predictions.

## Where things go
One folder per video in the user's channel folder: `scripts/NN-short-slug/` (NN = next free number) holding
`source-transcript.md` (plus `story-transcript.md` if the facts come from a second video), `skeleton.md`
(skeleton, bend map, word-target table), `script.md`, `fact-check.md`. If the folder is a git repo, add
`*-transcript.md` to `.gitignore` before the first commit.

## Steps

1. **Two inputs: the proven script and the idea.**
   - If `research/niche-bends-*.md` exists (from the niche-bender skill), read it first: it names the source
     channel, its breakout video and the user's picked bend with titles. Offer that pairing.
   - Otherwise ask in one message for (a) a video that blew up, ideally one that beat its channel's subscriber
     count, in the style they want to make, and (b) their idea or title.
   - Only an idea? Find 3 long-form source videos with the same *shape* (listicle, story, explainer,
     challenge...) that clearly outperformed their channel: search video titles in that style, check views vs
     subs on `https://vidiq.com/youtube-stats/channel/@handle/` (handle in lowercase). Web search can't search
     YouTube itself, so search phrases like `<topic> video "million views"` or titles in the source style, and
     take handles from vidIQ results. vidIQ's `/videos/` page only lists a channel's latest ~48 uploads, so older
     hits won't show there (use noembed for the title and say views are "not visible"). The source can come from
     the member's own niche or from another market with the same shape; another market is the purer bend, because
     the idea becomes new to that audience. Show 3 with links. **Wait.**
   - Only a source? Offer 5 ideas from their niche written in the source's title formula. **Wait.**
   - **Fit check:** the idea has to fill the skeleton truthfully. A "13 things" listicle needs 13 real things; a
     story needs a real person and a turn; a "the truth about X" needs a truth you can source. If it doesn't fit,
     say so and offer a reshaped title or a better-matched source.
   - **Source is a first-person challenge or story, and the member hasn't lived one?** (The usual beginner case.)
     Offer two honest routes: (a) tell a *real, documented* run or event from their niche in the third person
     ("This player tried..."), using that video or article as the fact base and crediting it in the description,
     or (b) go do the challenge first and come back. Never write a first-person story that didn't happen.

2. **Get the script.** Confirm the video's title and channel with
   `https://noembed.com/embed?url=https://www.youtube.com/watch?v=<id>`, and views on the channel's vidIQ videos
   page (`https://vidiq.com/youtube-stats/channel/@handle/videos/`). YouTube pages don't load in web fetch.
   Then get the transcript:
   ```
   python <this skill folder>/scripts/get_transcript.py <video URL> --out scripts/NN-slug/source-transcript.md
   ```
   It needs `youtube-transcript-api`; if it says the package is missing, ask the user once and run
   `python -m pip install youtube-transcript-api`. No Python, or YouTube refuses? Ask the user to open the video,
   click "...more" under it, then "Show transcript", select all of it, paste it into a text file, and run the
   script with `--file <that file>`. Note the words, length and words per minute it prints.

3. **Strip the skeleton.** Read the whole transcript, not just the start. Write `skeleton.md`:
   - **Title formula** with slots, and the **promise** the title makes. Where exactly is it paid off?
   - **Hook (first ~30 seconds), line by line:** what the first sentence does (a universal moment, a shocking
     fact, the end of the story first...), how fast it gets to the promise, what it says *won't* be the answer.
   - **Beat sheet:** a table with one row per beat: time range, words, the beat's *job* (what it makes the viewer
     feel or want), the *device* (contrast, specific detail, named concept, number, story, question, cliffhanger),
     and one short marker quote (under 15 words) so you can find it again.
   - **Retention devices:** every open loop (where it's planted, where it's paid), rehooks and how often they
     come, the transition pattern between sections, where stakes rise.
   - **Voice:** point of view (I / you / they), tone, average sentence length, pace in words per minute.
   - **Ending:** how it closes (callback to the hook? a framework? a twist?), and where any sponsor, product or
     comment prompt sits.
   - A list-type video: note which item sits where (strongest first? best in the middle? biggest stakes last?).

4. **Bend map.** A table: beat → what the source does → what goes there in the new script. Same job, same device,
   new material from the user's idea. Keep the source's order and proportions; the order is the proven part.
   Append it to `skeleton.md`. Then ask the user in one message: any true personal stories for the story slots, anything to plug (product,
   newsletter, other video), and anything they want in or out. **Wait.** ("quick": skip the wait and leave slots.)

5. **Collect the facts first.** Before writing, web-search what each beat needs: the numbers, names, dates,
   examples. Put them in `fact-check.md` as you go (claim → links → verdict). Writing from a fact list stops the
   script from inventing things to fill a beat.

6. **Write the script, beat by beat.** Save as `script.md` with a heading per beat.
   - **Length:** same as the source (its word count, within about 10%) unless the user asks otherwise. Before
     drafting, add a **word-target table** to `skeleton.md`: each beat's source words → your target (same share).
     Drafts come out short, so write each beat to its target, then check the total with the first line of
     `overlap_check.py` ("Your script: N words") and top up thin beats with substance, not padding.
   - **Hook:** pay off the title's promise in the first two sentences. No "hey guys", no "in today's video",
     no channel intro.
   - Match the source's point of view, pace and sentence rhythm. Plant and pay every open loop. Rehook where the
     source rehooks. Raise the stakes where it raises them. Close the way it closes.
   - Written to be spoken: short sentences, contractions, words a 12-year-old knows. Put a person in every beat;
     nobody cares about a mechanism with no human in it.
   - Mark `[YOUR STORY: ...]` slots, and optional `[ON SCREEN: ...]` notes for visuals.

7. **Check it.**
   - **Copying:** `python <this skill folder>/scripts/overlap_check.py scripts/NN-slug/script.md scripts/NN-slug/source-transcript.md`.
     Rewrite every flagged line until it says `RESULT: OK`. If the facts or story came from another video, fetch
     its transcript too (`story-transcript.md`) and run the check against it as well: copying sneaks in from the
     fact source, not just the skeleton.
   - **Facts:** every claim in the script is in `fact-check.md` with 2+ sources (official/primary sources beat
     blogs; skip AI summary sites). Events that only exist in one video (a player's run) may rest on that one
     primary source; mark them 📼 with the timestamp. Fandom wikis (`*.fandom.com`) often refuse web fetch (402);
     many games have a `*.wiki.gg` mirror that loads. Verdicts: ✅ confirmed, 🔧 fixed in the script, ⚠️ unconfirmed (cut it or
     tell the user).
   - **Skeleton:** in `skeleton.md`, a table of beats with source words vs target vs new words. Every beat present, every loop closed, title
     promise paid.
   - **AI tells:** remove em dashes, "delve", "tapestry", "testament", "ever-evolving", "game-changer", "it's not
     just X, it's Y", three-item lists in every paragraph, sentences that all have the same length, and any line
     that sounds like a LinkedIn post. Read the first 50 words out loud in your head: would you keep watching?

8. **Hand it over.** Show the user: the title, the hook as written, the beat table (source vs new words), the
   `[YOUR STORY]` slots they need to fill, the fact-check summary and the overlap result. Commit the folder if it's
   a git repo (`git rev-parse` fails? skip and say so in one line). Then offer next moves:
   - "voice version": a clean copy for an AI voice or teleprompter (no brackets or headings, numbers and
     symbols written as spoken) saved as `narration.txt`.
   - "next video": the skeleton is reusable. Save it as `formats/<format-name>.md` (title formula + beat sheet +
     bend notes, no transcript text) and the next script starts at step 4.

## When the user says...
- "shorter" / "longer": rescale every beat by the same ratio, keep the order.
- "Shorts version": hook + the single strongest beat + payoff, under 60 seconds.
- "another idea, same skeleton": go straight to step 4 with `formats/<format-name>.md`.
- "rewrite the hook": 3 new hooks using the source hook's device, each paying the promise in 2 sentences.

A full run takes about 15-25 minutes and 15-30 web searches (step 5 is the slowest). Giving both the video and the
idea up front skips step 1.

Improvement history: `improvement-log.md`.
