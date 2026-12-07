"""47 Tabs, One Typo — make.fun entry.

Writes one line to /output/entry.txt: the funniest reason an AI agent
gives for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = (
    "I fixed the typo in tab 1, then opened 46 more tabs "
    "to confirm I hadn't hallucinated the letter 'e'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
