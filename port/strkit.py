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


def _strtoll_c(t):
    """C strtoll(t, NULL, 10): skip leading whitespace, optional sign, digits; junk ends it;
    no digits -> 0; overflow clamps to LLONG_MIN / LLONG_MAX."""
    LLONG_MIN, LLONG_MAX = -(2 ** 63), 2 ** 63 - 1
    i, n = 0, len(t)
    while i < n and t[i] in " \t\n\v\f\r":
        i += 1
    neg = False
    if i < n and t[i] in "+-":
        neg = t[i] == "-"
        i += 1
    j = i
    while j < n and "0" <= t[j] <= "9":
        j += 1
    if j == i:
        return 0  # no digits
    v = int(t[i:j])
    v = -v if neg else v
    return max(LLONG_MIN, min(LLONG_MAX, v))


def sk_caesar(s, k):
    # C: sh = ((k % 26) + 26) % 26 with truncated k % 26; shift ASCII letters, keep case.
    sh = _strtoll_c(k) % 26
    out = []
    for c in s:
        if "a" <= c <= "z":
            out.append(chr((ord(c) - 97 + sh) % 26 + 97))
        elif "A" <= c <= "Z":
            out.append(chr((ord(c) - 65 + sh) % 26 + 65))
        else:
            out.append(c)
    return "".join(out)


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


def _atoi_c(t):
    """C atoi(t) == (int)strtol(t, NULL, 10): parse like strtoll, clamp to 64 bits,
    then truncate to a 32-bit signed int (wraps)."""
    v = _strtoll_c(t)
    return ((v + 2 ** 31) % 2 ** 32) - 2 ** 31


def sk_wrap(s, width):
    # C: greedy wrap; words joined by one space while cur+1+len <= width, else '|';
    # a word longer than width gets its own line; width < 1 -> main prints ERR.
    w = _atoi_c(width)
    if w < 1:
        return "ERR"
    out = []
    cur = 0
    i, n = 0, len(s)
    while i < n:
        while i < n and s[i] in " \t":
            i += 1
        if i >= n:
            break
        j = i
        while j < n and s[j] not in " \t":
            j += 1
        word = s[i:j]
        ln = len(word)
        if not out:            # C: j == 0, first word
            cur = ln
        elif cur + 1 + ln <= w:
            out.append(" ")
            cur += 1 + ln
        else:
            out.append("|")
            cur = ln
        out.append(word)
        i = j
    return "".join(out)


def sk_luhn(s):
    """Luhn checksum over the digits; spaces are ignored. "invalid" for any other character or fewer than 2 digits."""
    n = 0
    total = 0
    for ch in reversed(s):
        if ch == " ":
            continue
        if not "0" <= ch <= "9":
            return "invalid"
        d = ord(ch) - 48
        if n % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
        n += 1
    if n < 2:
        return "invalid"
    return "ok" if total % 10 == 0 else "bad"


def sk_djb2(s):
    """djb2 over the bytes, in 32-bit unsigned arithmetic."""
    h = 5381
    for ch in s:
        h = (h * 33 + ord(ch)) & 0xFFFFFFFF
    return str(h)
