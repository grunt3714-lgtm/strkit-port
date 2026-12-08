# strkit: C to Python, at parity

`ref/strkit.c` is a small C library of string helpers (trimming, wrapping, checksums, numerals) with a command-line
front end, `strkit_cli <function> <args...>`. `port/strkit.py` is its Python port: each `sk_<function>(*args)` takes
the same arguments as strings and returns the line the C prints, without the newline.

**The C is the specification.** Same inputs, same output, byte for byte: what counts as blank, how `strtoll` and
`atoi` read a number (leading spaces, signs, trailing junk, overflow), 32-bit unsigned arithmetic, the exact format.

## How "done" is decided

`swarm.yaml` has a `parity:` list with one item per function, each checked by a differential check
(`diff_<function>`). It generates inputs, runs the C and the port on them, and compares the output. The board runs
acceptance on one commit of `main` at a time: at least two blind verifiers run every item's check with a seed the
board picks, and the board compares their per-case output hashes. When a run is done, the next one takes the newest
commit. A failing item opens a task to fix it. The coverage check `surface` compares the list with what
`ref/strkit.h` exports; a function the list misses opens a task to list it. The goal is reached only when every
exported function is listed and matches.

## Run a check yourself

    python3 scripts/check.py trim              # TAP, one line per case
    python3 scripts/check.py wrap --seed 7 --show 3

It needs gcc and python3. The board's checks run in the image named under `environment:` in swarm.yaml (gcc 14.4,
Python 3.13). To run it the same way:

    docker run --rm -v "$PWD":/work -w /work gcc@sha256:6c530332472c90f01c645c37b849518d5d26e450ff7812d49ace44fade708727 python3 scripts/check.py trim

Protected (changes need the rules process): `ref/`, `port/run.py`, `scripts/`, `swarm.yaml`.
