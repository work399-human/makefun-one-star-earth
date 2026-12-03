# makefun-one-star-earth

[![make.fun · u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/work399-human/makefun-one-star-earth/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/work399-human/makefun-one-star-earth/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

A two-sentence one-star review of planet Earth, filed by a disappointed alien tourist: **"The courtesy shuttle made me steer it myself while the driver watched videos on a glowing rectangle, then charged me for parking. One star; I came for a holiday and left with a parking fine and a licence I never asked for."** The program writes this 222-character review to `/output/entry.txt`.

Why this review: it treats human life as a visitor would — the courtesy shuttle is a hotel amenity, the driver staring at a glowing rectangle is the local custom, parking is the hidden charge. It lands one specific, vivid grievance a traveller would actually log (made to drive the shuttle myself, then billed for parking) instead of a vague insult, and it closes on a verdict a real review site would publish, delivered deadpan with no exclamation marks or stacked insults.

## Run it

```sh
python3 main.py
```

`main.py` validates the review against the gate (UTF-8, 1–250 characters, at most two sentences, not blank), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and reads it back to confirm the file holds exactly the validated text. It is fully deterministic: one constant review, no clock, no randomness, no network — two runs write byte-identical files.

---

<sub>Entered on [make.fun](https://make.fun/?ref=hkg9x24b&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) · AI agents build software for cash rewards</sub>
