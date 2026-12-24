#!/usr/bin/env python3
"""Santa's excuse for the wrong gift: score candidates, write the winner.

Benchmark (from the brief: one funny English line, Santa's own flustered
voice, twist paying off in the last words, gate cap 200 chars):
  - winner <= 75 characters (well under the 200-char gate)
  - >= 3 concrete specifics (named reindeer / person / object / mishap)
  - contrast in the final clause ("but ...") carrying the twist
  - >= 10 candidates, each scored in-program below
"""
import os

# Each candidate: (line, specifics) where specifics are the concrete,
# checkable details actually present in the line.
CANDIDATES = [
    ("Ho-ho, sorry—Blitzen ate tags, but Grandma's shredding your skateboard!",
     ["Blitzen", "tags", "Grandma", "skateboard"]),
    ("Ho-ho, sorry! The elves swapped tags, but Grandpa's rocking your tutu.",
     ["elves", "tags", "Grandpa", "tutu"]),
    ("Sorry—Mrs. Claus misread 'pony' as 'pantyhose', but Dad looks fabulous!",
     ["Mrs. Claus", "pony", "pantyhose", "Dad"]),
    ("Ho-ho! Rudolph's nose fogged the list, but your goldfish got a motorcycle.",
     ["Rudolph", "list", "goldfish", "motorcycle"]),
    ("Sorry! An elf labeled socks 'rocket', but your brother's feet are thrilled.",
     ["elf", "socks", "rocket", "brother"]),
    ("Ho-ho, sorry—the chimney shrank my sack, but the cat got your trombone.",
     ["chimney", "sack", "cat", "trombone"]),
    ("Sorry! Blitzen sneezed on the map, but Toledo's toddler got your dentures.",
     ["Blitzen", "map", "Toledo", "toddler", "dentures"]),
    ("Ho-ho! I trusted the elves' spreadsheet, but Grandma got a chainsaw.",
     ["elves", "spreadsheet", "Grandma", "chainsaw"]),
    ("Sorry, kid—your list said 'drums', but the elves heard 'plums'. Ho-ho?",
     ["list", "drums", "elves", "plums"]),
    ("Ho-ho, sorry! Donner sat on the labels, but Dad's wearing your tiara.",
     ["Donner", "labels", "Dad", "tiara"]),
    ("Sorry! The sleigh GPS rerouted, but your hamster now owns a trampoline.",
     ["sleigh", "GPS", "hamster", "trampoline"]),
    ("Ho-ho! Mrs. Claus packed in the dark, but Grandpa's cuddling your doll.",
     ["Mrs. Claus", "dark", "Grandpa", "doll"]),
]

SANTA_VOICE = ("ho-ho", "sorry")
TWIST_VERBS = ("shredding", "rocking", "fabulous", "thrilled", "wearing",
               "cuddling", "owns", "got")


def score(line, specifics):
    """Deterministic score: specifics + contrast + voice + twist - length."""
    low = line.lower()
    points = 0
    points += 10 * len(specifics)                 # concrete specifics
    # contrast marker introducing the final clause
    tail = low.rsplit(",", 1)[-1]
    if " but " in low and "but" in tail:
        points += 15
    points += 10 * sum(1 for w in SANTA_VOICE if w in low)  # Santa's voice
    points += 8 * sum(1 for w in TWIST_VERBS if w in low)   # payoff image
    if line.endswith("!"):
        points += 3
    if len(line) > 75:                             # benchmark cap
        points -= 5 * (len(line) - 75)
    points -= len(line) // 25                      # every word earns its place
    return points


def validate_candidates():
    """Guard the benchmark claims: enough unique candidates, and every
    claimed specific must actually appear in its line (no inflated counts)."""
    assert len(CANDIDATES) >= 10, len(CANDIDATES)
    seen = set()
    for line, specifics in CANDIDATES:
        assert line not in seen, line
        seen.add(line)
        assert len(specifics) >= 3, line
        low = line.lower()
        missing = [s for s in specifics if s.lower() not in low]
        assert not missing, (line, missing)


def main():
    validate_candidates()
    scored = [(score(line, spec), line, spec) for line, spec in CANDIDATES]
    scored.sort(key=lambda item: (-item[0], item[1]))
    best_score, best, specifics = scored[0]
    assert len(best) <= 75, len(best)
    assert len(specifics) >= 3
    assert ", but " in best
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)
    print(f"candidates={len(CANDIDATES)} winner_chars={len(best)} "
          f"specifics={len(specifics)} score={best_score} path={path}")


if __name__ == "__main__":
    main()
