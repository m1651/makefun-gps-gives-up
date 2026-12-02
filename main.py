"""Where the GPS Finally Gives Up.

The line works because it is a resignation with receipts, not a
malfunction report: the GPS has been counting -- four ignored turns --
and quits its job in a huff, demoting itself to the one function it
cannot fail at, telling the time. The specific number is what makes
the blame land: the device kept score while the driver ignored it, so
its surrender is personal and passive-aggressive rather than generic.
It is instantly got, it is spoken by the device in its own flat voice,
and it contains no stock recalculating or signal-loss wording.
"""

ENTRY = "You ignored that turn four times. From now on, I'm just a clock."

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Gate-checks: 1-200 chars, single line, non-blank, no padding.
    assert 1 <= len(ENTRY) <= 200, f"length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written file does not match ENTRY"
    print(f"OK: {len(ENTRY)} chars -> /output/entry.txt")
