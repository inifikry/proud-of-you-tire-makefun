"""Text From Dad: writes one dad text reply to /output/entry.txt."""

import os

LINE = "Proud of you. Now go put air in that front left tire, it's been low since Easter."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
