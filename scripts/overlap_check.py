"""Check that a bent script copies the skeleton, not the words. Python 3.8+, standard library only.

    python overlap_check.py <your script.md> <source transcript.md> [--min 6]

Lists every run of --min or more words (default 6) your script shares with the source, longest first,
and the share of your words that sit inside those runs. Timestamps, markdown, [bracket notes] and
punctuation are ignored. Exit code 1 if any run is 8+ words or the share is above 3%: rewrite those lines.
Short stock phrases ("at the end of the day") can show up at 6-7 words; judge those yourself.
"""
import argparse
import re
import sys


def words(path, is_script):
    text = open(path, encoding="utf-8", errors="replace").read()
    if is_script:
        text = re.sub(r"^\s*#.*$", " ", text, flags=re.M)        # headings
        text = re.sub(r"^\s*\|.*\|\s*$", " ", text, flags=re.M)  # tables
    else:
        text = re.sub(r"^(Source|Language|Length|Someone else's).*$", " ", text, flags=re.M)
    text = re.sub(r"\[[^\]]*\]", " ", text)                       # [0:30], [YOUR STORY: ...]
    text = text.lower().replace("’", "'")
    return re.findall(r"[a-z0-9']+", text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("source")
    ap.add_argument("--min", type=int, default=6)
    a = ap.parse_args()
    mine, theirs = words(a.script, True), words(a.source, False)
    n = a.min
    if len(mine) < n:
        sys.exit("Script too short to check.")
    grams = {tuple(theirs[i:i + n]) for i in range(len(theirs) - n + 1)}
    hit = [False] * len(mine)
    for i in range(len(mine) - n + 1):
        if tuple(mine[i:i + n]) in grams:
            for j in range(i, i + n):
                hit[j] = True
    runs, i = [], 0
    while i < len(mine):
        if hit[i]:
            j = i
            while j < len(mine) and hit[j]:
                j += 1
            runs.append(" ".join(mine[i:j]))
            i = j
        else:
            i += 1
    share = 100 * sum(hit) / len(mine)
    counts = {}
    for r in runs:
        counts[r] = counts.get(r, 0) + 1
    runs = sorted(counts, key=lambda r: -len(r.split()))
    sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None
    print(f"Your script: {len(mine)} words · source: {len(theirs)} words")
    print(f"Shared runs of {n}+ words: {sum(counts.values())} · share of your words inside them: {share:.1f}%")
    for r in runs:
        times = f" (x{counts[r]})" if counts[r] > 1 else ""
        print(f"  [{len(r.split())}] {r}{times}")
    bad = share > 3 or any(len(r.split()) >= 8 for r in runs)
    print("RESULT: rewrite the lines above in your own words." if bad else "RESULT: OK, skeleton only.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
