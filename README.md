# Script Bender

A Claude Code skill that writes your YouTube scripts by **script bending**: take a video that already went viral,
strip its script down to the skeleton (the hook, the beats, the open loops, the way stakes rise, the ending), and
put your own idea on that skeleton. You get a full script built on a structure that already held millions of
viewers, with zero copied sentences, every fact checked, and gaps marked where only *your* true stories belong.

Built for the [AI Leveling Guild](https://www.skool.com/ai-leveling-guild-8253) (Quest 3), free for anyone.
Pairs with [niche-bender](https://github.com/Ladnopoka/niche-bender) (Quest 2): niche bending picks what your
channel is about, script bending picks what each video says.

## Install (one message to Claude)

Open Claude Code (desktop app, Code tab) in your channel folder and say:

> Clone https://github.com/Ladnopoka/script-bender into my personal Claude skills folder, then tell me when it's ready.

(That folder is `C:\Users\<you>\.claude\skills\script-bender` on Windows, `~/.claude/skills/script-bender` on Mac. Claude knows where it is.)

Install it there only, never inside your channel folder (it would end up as a repo inside your repo). Already
cloned it into your channel folder by mistake? Ask Claude to move it to the skills folder.

Start a new chat afterwards so Claude picks it up. Update later: *"Pull the latest script-bender skill."*

## Use it

- `/script-bender <link to a viral video> <your idea or title>`: the fastest way in.
- `/script-bender`: did Quest 2? It reads your `research/niche-bends-...md` file and suggests the pairing.
  Otherwise it asks what you've got (a video, an idea, or both) and finds the rest.
- Or just say *"script bend this video into my idea: ..."*.

Best sources: long videos that got far more views than their channel has subscribers, in the style you want to
make (listicle, story, explainer...). That means the script did the work, not the creator's fame.

What you get, in `scripts/01-your-video/` in your folder:
- `skeleton.md`: the source's script taken apart, beat by beat
- `script.md`: your new script, same skeleton, your idea, `[YOUR STORY]` slots for true stories only you can tell
- `fact-check.md`: every claim with its sources

Then keep going: "voice version" (clean text for an AI voice), "shorter", "Shorts version",
"another idea, same skeleton".

## Needs Python (for the transcript)

The skill pulls the source video's transcript with a small free Python package. If Python isn't installed, ask
Claude *"is Python installed? If not, help me install it."* The first run asks to install the package
(`youtube-transcript-api`); say yes.

No Python? Still works: open the video on YouTube, click **...more** under it, then **Show transcript**,
select it all, paste it into a text file, and give Claude that file.

## Credit

I learned script bending from **Tim Danilov** ([YouTube](https://www.youtube.com/@timdanilov) ·
[Art of YouTube](https://whop.com/art-of-youtube/)). He teaches it far deeper than this skill does. If you want to go
pro, go learn from him. This skill is my own write-up of how I use it on my channels, not his course material.

## License

MIT. Use it, change it, share it. Scripts you make with it are yours; the source videos' words are not, so keep
transcripts private.

⚔️ Jev
