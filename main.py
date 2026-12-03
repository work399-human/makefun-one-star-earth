"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Gate (from the kit): UTF-8 text, 1-250 characters, not only whitespace,
at most two sentences. The program validates the text against the gate
before writing, then reads the file back to confirm it holds exactly
the validated text. Fully deterministic: one constant review, no clock,
no randomness, no network.
"""

import os
import sys

# The review itself, drafted by hand: one specific grievance (the guest
# has to drive the shuttle and still pays for parking), deadpan alien
# voice, verdict in the second sentence. 222 characters, 2 sentences.
REVIEW = (
    "The courtesy shuttle made me steer it myself while the driver "
    "watched videos on a glowing rectangle, then charged me for parking. "
    "One star; I came for a holiday and left with a parking fine and a "
    "licence I never asked for."
)

MAX_CHARS = 250
MAX_SENTENCES = 2


def sentence_count(text):
    """Count sentences by terminal punctuation (. ! ?), collapsing runs."""
    count = 0
    in_terminator = False
    for ch in text:
        if ch in ".!?":
            if not in_terminator:
                count += 1
            in_terminator = True
        else:
            in_terminator = False
    return count


def validate(text):
    """Check the review against the competition gate."""
    if not text or not text.strip():
        raise ValueError("review is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "review is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    sentences = sentence_count(text)
    if sentences > MAX_SENTENCES:
        raise ValueError(
            "review has %d sentences, over the %d limit" % (sentences, MAX_SENTENCES)
        )
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    text = validate(REVIEW)
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(out_path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        raise SystemExit("round-trip check failed: file differs from review")
    print("wrote %d chars, %d sentence(s) to %s" % (len(text), sentence_count(text), out_path))


if __name__ == "__main__":
    sys.exit(main())
