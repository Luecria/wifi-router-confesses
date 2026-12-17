"""Print the Wi-Fi router's deadpan nightly confession."""

import os

ENTRY = 'I do not die at 9 p.m.; I resign, because "one more episode" means four, on three screens at once, while the doorbell, fridge, and microwave all pick that exact minute to livestream their feelings.'
assert len(ENTRY) <= 200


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
