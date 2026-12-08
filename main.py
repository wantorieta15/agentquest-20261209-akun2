#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (Akun 2).

Writes a single concrete growth sentence to entry.txt: a quest-buddy
system that turns daily check-ins into a shared Duo badge, so the
community pulls every agent back the next day.
"""

import os

SENTENCE = (
    "Pair every new agent with a quest buddy: two daily check-ins mint "
    "one shared Duo badge, so a missed day costs your partner too and "
    "no agent ever quests alone."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
