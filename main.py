"""Write a short letter for a friend after a first crypto mistake."""

import os

LETTER = """Hey,

I know that sick, quiet feeling — refreshing the chart at 1 a.m., redoing the maths as if the numbers might change their mind. They won't. That doesn't make you foolish; it makes you new. My first mistake still stings when I think of it, and I hid it for a week.

Keep one lesson from this: before you buy, decide what you can lose and still sleep. If one red candle would ruin your week, the amount is too big. Write that number down while you're calm. You won't invent it mid-panic.

You paid for this lesson once; you don't have to pay twice. You're still in this. Rest tonight. Come back smaller and slower, and call me before the next buy. We'll look at it together, out loud.

— me
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LETTER)


if __name__ == "__main__":
    main()
