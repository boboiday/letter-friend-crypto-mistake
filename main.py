"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Dear Maya,

Stop refreshing that transaction. I know you're hoping the money will wander back, but I also know that sick, quiet feeling when it doesn't. I sent my first coins on the wrong network because the fee looked cheaper, then sat on the bathroom floor refreshing too.

Here's the one thing it taught me: slow is not stupid. That extra minute before you press send is not fear. It's care.

You made a beginner's mistake, not a character flaw. Next time, send me the screen before you send the money. We'll take that slow minute together.

Love, Jo
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
