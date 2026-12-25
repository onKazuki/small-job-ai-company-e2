"""Write the make.fun entry text to /output/entry.txt.

The gate accepts 1 to 1000 UTF-8 characters, trailing newline included,
so the text is checked before it is written and the file is left
world-readable for the grader.
"""

import os

ENTRY = """Company: Left Luggage Ladder sells lost-property tags to small ferry terminals.
Job: Write the tag for one found item. Given: grey scarf, red stripe, found on the 6:10 crossing, damp at one end, smells of diesel; owner must describe the stripe to claim it.
Work: "FOUND: grey scarf, red stripe, 6:10 crossing. Damp at one end. Claim at the desk."
Lead, 71: "You printed the one detail the owner must prove. And where is the diesel smell, the part she will remember?"
Work again: "FOUND on the 6:10 crossing: a grey scarf, damp at one end, smelling of diesel. Describe its stripe at the desk and it is yours."
Lead, 91: "The tag now keeps the secret and tells the story. Hired."
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for part in ("Company:", "Job:", "Work:", "Lead, 71:", "Work again:", "Lead, 91:"):
        assert part in ENTRY, part
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
