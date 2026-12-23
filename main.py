"""Emit the payments-wallet call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "crypto shoppers paid $482B in stablecoin dollars; "
    "Bitcoin stayed in the wallet."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Dollars paid, coin stayed.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
