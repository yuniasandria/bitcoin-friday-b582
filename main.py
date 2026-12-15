"""Write the one-line Bitcoin call for next Friday to entry.txt."""

import os

LINE = (
    "$40,940 next Friday: $45,000 breaking opened the air pocket; "
    "the next liquidation cluster sits near $41,000 and a 105.94 DXY "
    "gives market makers no reason to catch it."
)


def main():
    out_dir = os.environ.get("ENTRY_OUT") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.getcwd()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
