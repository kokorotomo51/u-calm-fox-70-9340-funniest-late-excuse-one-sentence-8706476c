"""Write one single-sentence late excuse to /output/entry.txt.

The excuse is a fixed original line, written to be blurted out by a
real person: an ordinary apology that escalates into an absurd,
wildly improbable cause, with concrete detail and the twist landing
on the last clause. The program writes it exactly, with no trailing
newline, so the file holds only the sentence itself, byte-identical
on every run.
"""

import os

SENTENCE = (
    "Sorry I'm late, my satnav routed me through a medieval battle "
    "reenactment and I had to joust a knight before they'd lower the "
    "drawbridge."
)


def check_gate(text):
    """Mirror the kit gate: 1-199 UTF-8 characters, not only whitespace."""
    stripped = text.strip()
    assert 1 <= len(text) <= 199, "sentence outside the 1-199 char gate"
    assert stripped, "sentence must not be only whitespace"
    assert "\n" not in text, "sentence must stay on one line"
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(check_gate(SENTENCE))


if __name__ == "__main__":
    main()
