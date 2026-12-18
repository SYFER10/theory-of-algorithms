def build_table(pattern, alphabet):
    table = []

    for state in range(len(pattern) + 1):
        row = {}
        for ch in alphabet:
            part = pattern[:state] + ch
            # Գտնում ենք նմուշի ամենաերկար սկիզբը, որով ավարտվում է part-ը։
            k = min(len(pattern), len(part))
            while k > 0 and not part.endswith(pattern[:k]):
                k -= 1
            row[ch] = k
        table.append(row)

    return table


def finite_automaton_search(text, pattern):
    if pattern == "":
        return list(range(len(text) + 1))

    alphabet = set(text + pattern)
    table = build_table(pattern, alphabet)
    state = 0
    positions = []

    for i in range(len(text)):
        state = table[state][text[i]]
        if state == len(pattern):
            positions.append(i + 1 - len(pattern))

    return positions


if __name__ == "__main__":
    text = "ABABABCABAB"
    pattern = "ABAB"
    print("Համընկնումների սկզբնական դիրքերը՝", finite_automaton_search(text, pattern))
