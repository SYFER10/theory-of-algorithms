def kmp_simple(text, p):
    s = p + "$" + text
    pi = [0] * len(s)
    result = []
    k = 0

    for i in range(1, len(s)):
        while k > 0 and s[i] != s[k]:
            k = pi[k - 1]
        if s[i] == s[k]:
            k += 1
        pi[i] = k
        if k == len(p):
            result.append(i - 2 * len(p))

    return result


print(kmp_simple("abababcabab", "abab"))  # [0, 2, 7]