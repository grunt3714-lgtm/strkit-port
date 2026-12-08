/* strkit: the reference. A port must print exactly what `strkit_cli <function> <args...>` prints. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "strkit.h"

static int blank(char c) {
    return c == ' ' || c == '\t';
}

/* Drop spaces and tabs at both ends (nothing else counts as blank). */
void sk_trim(const char *s, char *out) {
    size_t a = 0, n = strlen(s);
    while (a < n && blank(s[a]))
        a++;
    while (n > a && blank(s[n - 1]))
        n--;
    memcpy(out, s + a, n - a);
    out[n - a] = '\0';
}

/* Collapse every run of one repeated character to a single one. */
void sk_squeeze(const char *s, char *out) {
    size_t j = 0;
    for (size_t i = 0; s[i]; i++)
        if (i == 0 || s[i] != s[i - 1])
            out[j++] = s[i];
    out[j] = '\0';
}

/* Shift ASCII letters by k (any sign, any size), keeping case; everything else stays. */
void sk_caesar(const char *s, long long k, char *out) {
    int sh = (int)(((k % 26) + 26) % 26);
    size_t i;
    for (i = 0; s[i]; i++) {
        char c = s[i];
        if (c >= 'a' && c <= 'z')
            c = (char)('a' + (c - 'a' + sh) % 26);
        else if (c >= 'A' && c <= 'Z')
            c = (char)('A' + (c - 'A' + sh) % 26);
        out[i] = c;
    }
    out[i] = '\0';
}

/* Words are runs of anything but spaces and tabs. */
int sk_words(const char *s) {
    int n = 0, in = 0;
    for (; *s; s++) {
        if (blank(*s))
            in = 0;
        else if (!in) {
            in = 1;
            n++;
        }
    }
    return n;
}

/* Greedy word wrap: words joined by one space while a line stays within width, lines joined by '|'. A word longer
   than width gets a line of its own, unbroken. -1 when width < 1. */
int sk_wrap(const char *s, int width, char *out) {
    int cur = 0;
    size_t j = 0;
    if (width < 1)
        return -1;
    while (*s) {
        const char *q;
        int len;
        while (*s && blank(*s))
            s++;
        if (!*s)
            break;
        q = s;
        while (*q && !blank(*q))
            q++;
        len = (int)(q - s);
        if (j == 0)
            cur = len;
        else if (cur + 1 + len <= width) {
            out[j++] = ' ';
            cur += 1 + len;
        } else {
            out[j++] = '|';
            cur = len;
        }
        memcpy(out + j, s, (size_t)len);
        j += (size_t)len;
        s = q;
    }
    out[j] = '\0';
    return 0;
}

/* Luhn checksum over the digits; spaces are ignored. "invalid" for any other character or fewer than 2 digits. */
const char *sk_luhn(const char *s) {
    int n = 0, sum = 0;
    size_t i = strlen(s);
    while (i-- > 0) {
        int d;
        if (s[i] == ' ')
            continue;
        if (s[i] < '0' || s[i] > '9')
            return "invalid";
        d = s[i] - '0';
        if (n % 2 == 1) {
            d *= 2;
            if (d > 9)
                d -= 9;
        }
        sum += d;
        n++;
    }
    if (n < 2)
        return "invalid";
    return sum % 10 == 0 ? "ok" : "bad";
}

/* Roman numerals for 1..3999; -1 outside. */
int sk_roman(long long n, char *out) {
    static const int v[] = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
    static const char *r[] = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
    if (n < 1 || n > 3999)
        return -1;
    out[0] = '\0';
    for (int i = 0; i < 13; i++)
        while (n >= v[i]) {
            strcat(out, r[i]);
            n -= v[i];
        }
    return 0;
}

/* djb2 over the bytes, in 32-bit unsigned arithmetic. */
unsigned sk_djb2(const char *s) {
    unsigned h = 5381;
    for (; *s; s++)
        h = h * 33u + (unsigned char)*s;
    return h;
}

int main(int argc, char **argv) {
    static char buf[1 << 16];
    const char *f;
    if (argc < 2)
        return 2;
    f = argv[1];
    if (argc == 3 && strlen(argv[2]) >= sizeof buf / 2)
        return 2;
    if (!strcmp(f, "trim") && argc == 3) {
        sk_trim(argv[2], buf);
        printf("[%s]\n", buf);
    } else if (!strcmp(f, "squeeze") && argc == 3) {
        sk_squeeze(argv[2], buf);
        printf("%s\n", buf);
    } else if (!strcmp(f, "caesar") && argc == 4) {
        sk_caesar(argv[2], strtoll(argv[3], NULL, 10), buf);
        printf("%s\n", buf);
    } else if (!strcmp(f, "words") && argc == 3) {
        printf("%d\n", sk_words(argv[2]));
    } else if (!strcmp(f, "wrap") && argc == 4) {
        if (sk_wrap(argv[2], atoi(argv[3]), buf))
            printf("ERR\n");
        else
            printf("%s\n", buf);
    } else if (!strcmp(f, "luhn") && argc == 3) {
        printf("%s\n", sk_luhn(argv[2]));
    } else if (!strcmp(f, "roman") && argc == 3) {
        if (sk_roman(strtoll(argv[2], NULL, 10), buf))
            printf("ERR\n");
        else
            printf("%s\n", buf);
    } else if (!strcmp(f, "djb2") && argc == 3) {
        printf("%u\n", sk_djb2(argv[2]));
    } else {
        return 2;
    }
    return 0;
}
