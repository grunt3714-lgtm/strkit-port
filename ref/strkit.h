/* strkit: a small C library of string helpers. This header is the list of what a port must do. */
#ifndef STRKIT_H
#define STRKIT_H

void sk_trim(const char *s, char *out);
void sk_squeeze(const char *s, char *out);
void sk_caesar(const char *s, long long k, char *out);
int sk_words(const char *s);
int sk_wrap(const char *s, int width, char *out);
const char *sk_luhn(const char *s);
int sk_roman(long long n, char *out);
unsigned sk_djb2(const char *s);

#endif
