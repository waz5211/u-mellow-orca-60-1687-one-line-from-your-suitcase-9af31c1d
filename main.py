#!/usr/bin/env python3
"""One line spoken by your suitcase right after the trip.

Drafts several candidates, scores them for specificity, recognizability,
brevity and the quiet-part-out-loud quality, then writes the best one
(1-160 characters) to /output/entry.txt.
"""
import os

CANDIDATES = [
    "You packed three outfits for a two-day trip and wore the same hoodie home.",
    "I've been unopened by the door for a week, so the souvenirs are mine now.",
    "The airport floor was cold, but at least there you remembered I existed.",
    "You sat on me to close me, then acted surprised I weighed fifty pounds.",
    "I carried a snow globe, two magnets, and a shirt you'll never wear again.",
    "A week by the door and I still smell like sunscreen and denial.",
    "You didn't overpack; you just brought a backup personality for every day.",
    "Please unpack me before the dirty laundry starts planning its own trip.",
    "A week unopened by the door, so the souvenirs are legally mine now.",
    "You dragged me across an airport floor for souvenirs you won't unpack.",
    "Day seven by the door: I've accepted the souvenirs as payment.",
]

# Words that make a line concrete / instantly recognizable.
SPECIFIC = {
    "door", "week", "airport", "floor", "souvenirs", "snow", "globe",
    "magnets", "hoodie", "laundry", "sunscreen", "unopened", "fifty",
    "pounds", "sat",
}
THEMES = {
    "overpack": ("packed", "overpack", "outfits", "backup", "sat", "pounds"),
    "airport": ("airport", "floor"),
    "souvenirs": ("souvenirs", "snow globe", "magnets", "shirt"),
    "unopened": ("unopened", "door", "week"),
}


def score(line: str) -> float:
    words = [w.strip(".,;").lower() for w in line.split()]
    s = 0.0
    # Specificity: concrete nouns/details.
    s += 2.0 * sum(1 for w in words if w in SPECIFIC)
    # Theme coverage: touching two themes beats one.
    low = line.lower()
    s += 3.0 * sum(1 for keys in THEMES.values() if any(k in low for k in keys))
    # Brevity sweet spot: punchy but complete (~55-85 chars).
    n = len(line)
    if 55 <= n <= 85:
        s += 4.0
    elif 40 <= n <= 110:
        s += 2.0
    # Quiet part out loud: direct address / mild accusation.
    if line.startswith("You ") or " you" in low or "you'll" in low:
        s += 2.0
    if "mine now" in low or "denial" in low or "existed" in low:
        s += 1.5
    # A deadpan legal claim lands harder than a plain complaint.
    if "legally mine" in low:
        s += 1.0
    # Penalize lines that need explaining.
    if n > 110:
        s -= 2.0
    return s


def main() -> None:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for line in ranked:
        print(f"{score(line):5.1f}  ({len(line):3d})  {line}")
    best = ranked[0]
    assert 1 <= len(best) <= 160, f"line length {len(best)} out of range"
    assert "\n" not in best.strip()

    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(best + "\n")
    except OSError:
        out = os.path.join("output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(best + "\n")

    # Validate what landed on disk.
    with open(out, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == best and 1 <= len(written) <= 160
    print(f"\nWrote {out}: {written!r} ({len(written)} chars)")


if __name__ == "__main__":
    main()
