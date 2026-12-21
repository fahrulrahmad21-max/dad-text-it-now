"""Text From Dad: one reply, maximum dad energy, 160 characters or fewer."""

import os

GREETING = "Ok. Your mother says hi."
BRAG = "I fixed the Wi-Fi by unplugging it, so I'm IT now."
COMPLAINT = "And who touched the thermostat? It was perfect at 68."

LINE = " ".join([GREETING, BRAG, COMPLAINT])


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
