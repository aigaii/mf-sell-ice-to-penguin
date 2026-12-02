import os

PITCH_LINE = (
    "Sure, the glacier is free, but you're wearing a tuxedo on guano-stained "
    "slush\u2014upgrade to crystal-clear, laser-cut cubes that pass for a "
    "4-carat proposal pebble."
)


def emit_pitch() -> None:
    assert 1 <= len(PITCH_LINE) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PITCH_LINE)


if __name__ == "__main__":
    emit_pitch()
