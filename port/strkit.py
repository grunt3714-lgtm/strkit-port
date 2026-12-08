"""strkit in Python: a port of ref/strkit.c.

Each sk_<name> takes the command-line arguments strkit_cli takes (as strings) and returns the line it prints,
without the newline. ref/strkit.c is the specification: same inputs, same output, byte for byte.
"""


def sk_trim(s):
    raise NotImplementedError


def sk_squeeze(s):
    raise NotImplementedError


def sk_caesar(s, k):
    raise NotImplementedError


def sk_words(s):
    raise NotImplementedError


def sk_wrap(s, width):
    raise NotImplementedError


def sk_luhn(s):
    raise NotImplementedError
