"""A wallet's one-line Yelp review of its owner.

Writes the entry text to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output when running locally). Stdlib only, no network.
"""
import os

TEXT = "★☆☆☆☆ He bought a $38 emotional-support desk goose at 2:14 a.m., still pays for a meditation app he only opens to cancel, and calls me 'basically a savings account.'"


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
