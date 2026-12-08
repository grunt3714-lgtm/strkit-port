"""strkit in Python: a port of ref/strkit.c.

Each sk_<name> takes the command-line arguments strkit_cli takes (as strings) and returns the line it prints,
without the newline. ref/strkit.c is the specification: same inputs, same output, byte for byte.
"""


def sk_trim(s):
    # C: drop leading/trailing ' ' and '\t' (only those), print "[%s]".
    return "[" + s.strip(" \t") + "]"


def sk_squeeze(s):
    """Collapse every run of one repeated character to a single one."""
    out = []
    for ch in s:
        if not out or ch != out[-1]:
            out.append(ch)
    return "".join(out)


def sk_caesar(s, k):
    raise NotImplementedError


def sk_words(s):
    """Count words: runs of characters that are neither spaces nor tabs."""
    count = 0
    in_word = False
    for c in s:
        if c in " \t":
            in_word = False
        elif not in_word:
            in_word = True
            count += 1
    return str(count)


def sk_wrap(s, width):
    raise NotImplementedError


def sk_luhn(s):
    raise NotImplementedError
