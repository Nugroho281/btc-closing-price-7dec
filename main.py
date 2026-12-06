"""Bitcoin Closing Price on 7 December -- make.fun entry.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt. Pure Python standard library,
deterministic, no network access, no reads outside this repository.

Call: Bitcoin closes at $47,289 -- buyers retest the $47,314
December 6 high on follow-through from the 7.04% rebound, stalling
$25 short as sellers defend the intraday peak.
"""

import os

ENTRY = (
    "Bitcoin closes at $47,289 as buyers retest the $47,314 December 6 high "
    "on follow-through from the 7.04% rebound, stalling $25 short as sellers "
    "defend the intraday peak."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
