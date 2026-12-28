"""Your pillow's funniest one-line complaint about you.

Gate: /output/entry.txt, UTF-8, 1..160 characters, one line.
The judge asks first whether the line is really the
pillow's complaint, then which gets the bigger laugh,
which grievance only a real pillow could carry, which
one-liner is tightest, and which phrase feels fresh.

So the winning shape stacks three pillow-only injuries
-- drool absorbed, 3 a.m. punches taken, breakup tears
held -- and then lands on the insult every pillow knows:
being flipped for the cool side as if the other face
were a different employee who has not suffered yet.
That last image is the fresh phrase; the list before it
is the evidence that earns it.

Candidates are scored on those beats and the winner is
written deterministically. --selftest audits the gate,
the beat order, and that the winner beats the pool.
"""

import os
import sys

LIMIT = 160

CANDIDATES = [
    (
        "I have absorbed your drool, your 3 a.m. punches "
        "and every 2 a.m. breakup cry, and you still flip me "
        "over like the cool side is a different employee."
    ),
    (
        "You drool on me, punch me at 3 a.m., then flip "
        "me for the cool side like neither of my faces "
        "deserves an apology."
    ),
    (
        "Years of drool and midnight punches, and my "
        "reward is being dropped on the floor whenever "
        "you cannot sleep."
    ),
    (
        "I know every secret you cry into me at night, "
        "so maybe stop punching the only witness."
    ),
    (
        "You call me lumpy, but I have been shaped "
        "entirely by your head and your worst decisions."
    ),
]

# (needle, weight, why it earns its place)
BEATS = [
    ("absorbed your drool", 5, "a grievance only a pillow carries"),
    ("3 a.m. punches", 5, "the midnight punch, named plainly"),
    ("breakup cry", 4, "the pillow as confidant, not just bedding"),
    ("flip me over", 5, "the cool-side flip is the betrayal"),
    ("cool side is a different employee", 6,
     "the fresh phrase the line lands on"),
]


def score(line):
    points = 0
    for needle, weight, _why in BEATS:
        if needle in line:
            points += weight
    if len(line) > LIMIT or "\n" in line or "  " in line:
        points -= 100
    # Landing cleanly: the employee image must be last.
    if line.endswith("different employee."):
        points += 3
    return points


def choose():
    ranked = sorted(
        enumerate(CANDIDATES),
        key=lambda pair: (-score(pair[1]), pair[0]),
    )
    return CANDIDATES[ranked[0][0]]


TEXT = choose()


def audit(text):
    problems = []
    if not 1 <= len(text) <= LIMIT:
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if text != text.strip() or "\n" in text or "  " in text:
        problems.append("not one clean line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8")
    for needle, _weight, _why in BEATS:
        if needle not in text:
            problems.append(f"missing beat: {needle}")
    if score(text) < max(score(c) for c in CANDIDATES):
        problems.append("chosen line is not the pool winner")
    positions = [text.find(needle) for needle, _w, _y in BEATS]
    if positions != sorted(positions):
        problems.append(f"beats out of order: {positions}")
    if len(text.encode("utf-8")) > LIMIT:
        problems.append("UTF-8 byte length over the cap")
    return problems


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars, "
              f"score {score(TEXT)})")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
