"""One Line Only: Your Cat's Honest Review of You — as filed by the cat."""

import os

REVIEW = "Food service: slow. Doors: always closed. Laptop: warm bed, 10/10. Would tolerate again."
LIMIT = 120

line = REVIEW.strip()
if not line or len(line) > LIMIT or "\n" in line:
    raise SystemExit("review must be one line of 1-%d chars, got %d" % (LIMIT, len(line)))

folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(folder, exist_ok=True)
with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(line)
