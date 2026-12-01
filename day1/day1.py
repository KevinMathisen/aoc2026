from collections import Counter
from math import prod


def main():

    with open("input", "r") as f:
        input = str(f.read())
    lines = input.strip().split("\n")

    counts = Counter(lines)

    top3 = [
        int(t[0])
        for t in sorted(counts.items(), key=lambda item: item[1], reverse=False)[:3]
    ]
    answer = prod(top3)

    return answer


if __name__ == "__main__":
    print(main())
