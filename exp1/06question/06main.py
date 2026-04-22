"""
Write a program to remove forbidden words from a file and generate a report.

"""

from collections import Counter

def sanitize(src,drop,report):
    with open(drop, 'r') as d:
        forbidden = d.read().split()

    with open(src, 'r') as s:
        words = s.read().split()

    count = Counter(words)
    filttered = [w for w in words if w not in forbidden]

    with open(src, 'w') as s:
        s.write(" ".join(filttered))

    with open(report, 'w') as r:
        for w in forbidden:
            r.write(f"{w}: {count[w]} times \n")

sanitize("source.txt", "drop.txt","report.txt")
print("Forbidden words removed and report generated.")