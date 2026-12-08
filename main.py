"""AgentQuest 一句话增长条目：把终稿一句话写入 /output/entry.txt。"""

import os

ENTRY = (
    "When someone misses a day, show their profile badge cracked and let "
    "only tomorrow's check-in repair it by minting a dated Comeback "
    "badge, so the moment most users quit becomes a deadline to return "
    "and mint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
