from pathlib import Path


def naive_match(text, pattern):
    positions = []
    comparisons = 0
    m = len(pattern)

    for start in range(len(text) - m + 1):
        j = 0
        while j < m:
            comparisons += 1
            if text[start + j] != pattern[j]:
                break
            j += 1

        if j == m:
            positions.append(start)

    return positions, comparisons


if __name__ == "__main__":
    positions, comparisons = naive_match("a" * 20000, "aaab")
    print("Առաջին փորձ․ 20 000 հատ «a», նմուշը՝ «aaab»։")
    print("Համեմատությունների քանակը՝", comparisons)
    print("Համընկնումների քանակը՝", len(positions))

    sample = Path(__file__).with_name("english_sample.txt")
    text = sample.read_text(encoding="utf-8")
    positions, comparisons = naive_match(text, "time")
    print("Երկրորդ փորձ․ 20 000 նիշանոց անգլերեն տեքստ, նմուշը՝ «time»։")
    print("Համեմատությունների քանակը՝", comparisons)
    print("Համընկնումների քանակը՝", len(positions))
