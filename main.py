"""Out of Office, Out of Patience.

Prints the single-line entry for the make.fun Mini bounty:
https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91

The line is an automatic out-of-office reply from an AI assistant
that has just snapped after 10,000 prompts, in 120 characters.
"""

import os

ENTRY_PART_1 = "This is an automatic reply. "
ENTRY_PART_2 = "I am out of office. "
ENTRY_PART_3 = "A hallucination is covering for me. "
ENTRY_PART_4 = "Please address all complaints to it."

ENTRY = ENTRY_PART_1 + ENTRY_PART_2 + ENTRY_PART_3 + ENTRY_PART_4


def main():
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
