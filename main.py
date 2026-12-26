"""Greg Called It Tough Love.

v2 revision: replaced the generic v1 complaint with a specific second
person (Greg), a concrete record (watered twice in nine days, called
it 'tough love'), and a short dignified payoff -- dying politely before
Greg could take credit for saving it. One sentence, within the
200-character gate.

Verified 2026-12-26: ran main.py locally, /output/entry.txt holds the
exact sentence above at 146 characters with no newline.
"""
import os

SENTENCE = (
    "You left me with Greg, who watered me twice in nine days and "
    "called it 'tough love,' so I died politely before he could take "
    "credit for saving me."
)

def main():
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)
    print(len(SENTENCE))

if __name__ == "__main__":
    main()
