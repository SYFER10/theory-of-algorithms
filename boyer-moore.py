def boyer_moore(text, p):
    n = len(text)
    m = len(p)
    last = {}
    for i in range(m):
        last[p[i]] = i

    result = []
    s = 0  

    while s <= n - m:
        j = m - 1  

        while j >= 0 and p[j] == text[s + j]:
            j -= 1

        if j < 0:
            result.append(s)
            s += 1
        else:
            bad_char = text[s + j]

            if bad_char in last:
                shift = j - last[bad_char]
            else:
                shift = j + 1

            if shift < 1:
                shift = 1

            s += shift

    return result

