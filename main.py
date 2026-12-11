import os

# Why this line, not a stock one: charger/save-work jokes ("find the
# charger", "save before it dies") are the predictable first ideas every
# entrant reaches for, so they read as interchangeable. The fan-as-
# standing-ovation reframe takes a specific, audible annoyance (the
# screaming fan at 1%) and flips its valence — the machine's distress
# becomes applause for the user — giving a named scene, a twist, and a
# consequence in one breath instead of generic panic advice.
LINE = "That screaming fan? At 1%, it's my standing ovation."


def main() -> None:
    assert 1 <= len(LINE) <= 120
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
