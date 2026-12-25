"""Funniest One-Line Review of Your Own Life in 2026.

Prints one line (at most 160 characters): a film critic's verdict
on my own year, sharp, self-mocking, and over in one breath.
"""

LINE = "Five stars for ambition, two for execution: I color-coded a planner in January; by December it was an organized diary of rescheduled naps."


def main() -> None:
    assert len(LINE) <= 160, f"line is {len(LINE)} characters, over the 160 limit"
    print(LINE)


if __name__ == "__main__":
    main()
