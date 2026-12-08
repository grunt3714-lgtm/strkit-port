"""Inputs for one function: python3 ref/gen.py <function>. Writes $SWARM_CASES_COUNT case files to $SWARM_OUT,
each a JSON list of the command-line arguments after the function name. Seeded by $SWARM_SEED."""
import json
import os
import random
import sys

fn = sys.argv[1]
rng = random.Random(f"{fn}:{os.environ.get('SWARM_SEED', '0')}")
out = os.environ["SWARM_OUT"]
n = int(os.environ.get("SWARM_CASES_COUNT", "200"))
PRINTABLE = [chr(c) for c in range(32, 127)] + ["\t"]
WORDS = ["a", "an", "the", "swarm", "board", "parity", "x", "verification", "of", "C", "port", "zz",
         "supercalifragilistic", "ok", "1234", "--", "it's"]


def text(k=None):
    k = rng.randint(0, 40) if k is None else k
    return "".join(rng.choice(PRINTABLE) for _ in range(k))


def runs():
    return "".join(rng.choice("aab  \t\t.xX") * rng.randint(1, 4) for _ in range(rng.randint(0, 12)))


def sentence():
    gaps = [" ", " ", " ", "  ", "\t", " \t "]
    words = [rng.choice(WORDS) for _ in range(rng.randint(0, 14))]
    s = "".join(w + rng.choice(gaps) for w in words)
    return rng.choice(["", " ", "\t"]) + s.rstrip(" \t") + rng.choice(["", " ", "  \t"])


def integer(lo, hi):
    return rng.choice([str(rng.randint(lo, hi)), str(rng.randint(-10 ** 20, 10 ** 20)), "0", "-1",
                       "9223372036854775807", "9223372036854775808", "-9223372036854775809",
                       " " + str(rng.randint(lo, hi)), "+" + str(rng.randint(lo, hi)), str(rng.randint(lo, hi)) + "x",
                       "abc", "", "-", "  -12"])


def card():
    digits = [rng.randint(0, 9) for _ in range(rng.randint(1, 18))]
    total = 0
    for i, d in enumerate(reversed(digits)):
        d = d * 2 if i % 2 == 0 else d
        total += d - 9 if d > 9 else d
    digits.append((10 - total % 10) % 10)
    s = "".join(map(str, digits))
    r = rng.random()
    if r < 0.2:     # one digit off
        i = rng.randrange(len(s))
        s = s[:i] + str((int(s[i]) + rng.randint(1, 9)) % 10) + s[i + 1:]
    elif r < 0.35:  # grouped with spaces
        s = " ".join(s[i:i + 4] for i in range(0, len(s), 4))
    elif r < 0.45:  # something that isn't a digit
        i = rng.randrange(len(s) + 1)
        s = s[:i] + rng.choice("-a/.\t") + s[i:]
    return rng.choice([s, s, s, "", "0", " 0 0 ", "00", "59"])


def case():
    if fn == "trim":
        return [rng.choice(["", " ", "\t", "  \t "]) + text() + rng.choice(["", " ", "\t", " \t  "])]
    if fn == "squeeze":
        return [rng.choice([runs(), text(), ""])]
    if fn == "caesar":
        return [text(), integer(-60, 60)]
    if fn == "words":
        return [rng.choice([sentence(), text(), runs()])]
    if fn == "wrap":
        return [sentence(), rng.choice([str(rng.randint(-2, 30)), str(rng.randint(1, 12)), "0", "5", "abc", "8x"])]
    if fn == "luhn":
        return [card()]
    if fn == "roman":
        return [rng.choice([str(rng.randint(1, 3999)), str(rng.randint(1, 3999)), "3999", "4000", "1", "0",
                            integer(-5, 5000)])]
    if fn == "djb2":
        return [text()]
    raise SystemExit(f"gen.py: no such function {fn!r}")


for i in range(n):
    with open(os.path.join(out, f"{fn}-{i:04}"), "w") as f:
        json.dump([str(a) for a in case()], f)
