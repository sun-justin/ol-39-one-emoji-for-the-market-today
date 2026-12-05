#!/usr/bin/env python3
"""One Emoji for the Market Today — ol-39.

Writes a single emoji to /output/entry.txt: the funniest, sharpest
one-glyph read on the crypto market on 6 December 2026.

v1 pick: MELTING FACE (U+1FAE0).

Why this first pick: on 5 December 2026 Bitcoin flushed to ~$41,500,
its lowest since January 2024, in the worst week since FTX — and the
melting face is the portfolio literally melting away in front of its
owner, no words needed. It reads at a glance: everything is dissolving.

REVISION (v2): the melting face is wrong for TODAY. A melt is slow;
5 December was not slow — it was a violent liquidation bloodbath.
In 24 hours ~$3.6-4 billion of leveraged positions were force-closed,
about 500,000 traders wiped out, Glassnode called it the largest
capitulation day in Bitcoin's history, and the week was the worst
since FTX. Headlines literally call it a bloodbath. So the pick
becomes DROP OF BLOOD (U+1FA78): one drop of blood says, at a glance,
"the market is bleeding out — longs got slaughtered". It is sharper
than the melt (a melt fits any slow red week; blood fits THIS day),
sharper than RIP (a dead-portfolio meme fits any crash) and sharper
than a plain chart-down (which only says "down", not carnage).

CODEPOINT CORRECTION (v2 fix): the first write of this revision
mistyped the codepoint as U+1FA75, which is LIGHT BLUE HEART, not
blood. The correct codepoint for DROP OF BLOOD is U+1FA78, verified
via unicodedata.name. Emoji pick unchanged — still DROP OF BLOOD.
"""

import os

EMOJI = "\U0001fa78"  # 🩸 DROP OF BLOOD (U+1FA78; was mistyped U+1FA75 = LIGHT BLUE HEART)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI + "\n")

if __name__ == "__main__":
    main()
