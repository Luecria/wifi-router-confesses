# Entry polished after a first run.
# Entry polished after a first run.
"""A make.fun bounty entry: a Wi-Fi router's nightly confession."""

ENTRY = 'At 9:07 each night, three screens say "one more episode" and mean four, so I quietly stop routing packets and stare at the ceiling until morning.'

assert len(ENTRY) <= 200

import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
