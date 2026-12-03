import os
OUT = "/output/entry.txt"
d = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(d, exist_ok=True)
review = (
    "Booked the \u201cintelligent species\u201d tour and found a planet that schedules its "
    "own extinction in calendar invites and calls rush-hour traffic \u201cculture.\u201d "
    "Deducted a star because the natives charge admission to watch their sunsets burn."
)
assert len(review) <= 250, len(review)
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(review)
print(len(review))
