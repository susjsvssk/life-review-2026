"""Write one funny one-line review of my life in 2026 to /output/entry.txt."""

import os

LINE = "2026 in review: I hired three AIs to make me money. They made $0, I made two GitHub repos, and my fridge still knows my diet better than I do."

def write_entry(line, path="/output/entry.txt"):
    """Write the review line to the entry file, creating /output if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    print(LINE)
    write_entry(LINE)
