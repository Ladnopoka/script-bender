"""Get a YouTube video's transcript for the script-bender skill. Python 3.8+.

    python get_transcript.py <video URL or ID> [--out FILE] [--block 30]
    python get_transcript.py --file pasted.txt [--out FILE]

Online mode needs one free package:  python -m pip install youtube-transcript-api
English first (manual captions, then auto captions, then a translation into English).

--file reads a transcript you copied from YouTube yourself (under the video: "...more" →
"Show transcript", select all, paste into a text file). Lines like "1:23" followed by text work.

Writes the transcript as timestamped blocks plus stats (words, length, words per minute).
"""
import argparse
import re
import sys

EN = ["en", "en-US", "en-GB", "en-CA", "en-AU"]


def video_id(s):
    m = re.search(r"(?:v=|youtu\.be/|shorts/|embed/|live/)([A-Za-z0-9_-]{11})", s)
    if m:
        return m.group(1)
    if re.fullmatch(r"[A-Za-z0-9_-]{11}", s):
        return s
    sys.exit(f"Can't find a video ID in: {s}")


def fetch_online(vid):
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
    except ImportError:
        sys.exit("Missing package. Run:  python -m pip install youtube-transcript-api\n"
                 "Or copy the transcript from YouTube yourself and use --file (see the top of this script).")
    try:
        if hasattr(YouTubeTranscriptApi, "list_transcripts"):  # library 0.x
            listing = YouTubeTranscriptApi.list_transcripts(vid)
        else:  # library 1.x
            listing = YouTubeTranscriptApi().list(vid)
        try:
            t = listing.find_transcript(EN)
        except Exception:
            t = next((tr for tr in listing if tr.is_translatable), None)
            if t is None:
                t = next(iter(listing))
            elif not t.language_code.startswith("en"):
                t = t.translate("en")
        lang = t.language_code
        segs = []
        for s in t.fetch():
            start = s["start"] if isinstance(s, dict) else s.start
            text = s["text"] if isinstance(s, dict) else s.text
            segs.append((float(start), text))
        return segs, lang
    except SystemExit:
        raise
    except Exception as e:
        sys.exit(f"No transcript from YouTube for {vid}: {type(e).__name__}: {str(e)[:300]}\n"
                 "Fallback: copy it from YouTube (\"...more\" -> \"Show transcript\") into a file and use --file.")


def parse_pasted(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    stamp = re.compile(r"^\s*(\d{1,2}):(\d{2})(?::(\d{2}))?\s*(.*)$")
    segs, cur_t, cur = [], None, []
    for line in raw.splitlines():
        m = stamp.match(line)
        if m:
            if cur_t is not None and cur:
                segs.append((cur_t, " ".join(cur)))
            a, b, c, rest = m.groups()
            cur_t = int(a) * 3600 + int(b) * 60 + int(c) if c else int(a) * 60 + int(b)
            cur = [rest] if rest.strip() else []
        elif line.strip():
            if cur_t is None:
                cur_t = 0.0
            cur.append(line.strip())
    if cur_t is not None and cur:
        segs.append((cur_t, " ".join(cur)))
    if not segs:
        sys.exit(f"No text found in {path}")
    return segs, "pasted"


def clock(sec):
    sec = int(sec)
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="?", help="YouTube URL or 11-character video ID")
    ap.add_argument("--file", help="a transcript you pasted into a text file")
    ap.add_argument("--out", help="write here instead of printing")
    ap.add_argument("--block", type=int, default=30, help="seconds per timestamped block (default 30)")
    a = ap.parse_args()
    if not a.video and not a.file:
        ap.error("give a video URL/ID or --file")

    if a.file:
        segs, lang = parse_pasted(a.file)
        src = a.file
    else:
        vid = video_id(a.video)
        segs, lang = fetch_online(vid)
        src = f"https://www.youtube.com/watch?v={vid}"

    clean = lambda t: re.sub(r"\s+", " ", t.replace("\n", " ")).strip()
    blocks, start, buf = [], None, []
    for t, text in segs:
        text = clean(re.sub(r"\[(music|applause|laughter|__)\]", " ", text, flags=re.I))
        if not text:
            continue
        if start is None:
            start = t
        if t - start >= a.block and buf:
            blocks.append((start, " ".join(buf)))
            start, buf = t, []
        buf.append(text)
    if buf:
        blocks.append((start, " ".join(buf)))

    words = sum(len(b.split()) for _, b in blocks)
    end = segs[-1][0] + 3
    minutes = max(end / 60, 0.1)
    head = (f"# Transcript\n\nSource: {src}\nLanguage: {lang}\n"
            f"Length: ~{clock(end)} · Words: {words} · Pace: ~{round(words / minutes)} words/min\n\n"
            "Someone else's words, for private study only. Don't publish or commit this file to a public repo.\n\n")
    body = "\n\n".join(f"[{clock(t)}] {b}" for t, b in blocks)
    out = head + body + "\n"
    if a.out:
        import os
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        open(a.out, "w", encoding="utf-8").write(out)
        print(f"Saved {a.out}: {words} words, ~{clock(end)}, ~{round(words / minutes)} wpm, language {lang}")
    else:
        sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None
        print(out)


if __name__ == "__main__":
    main()
