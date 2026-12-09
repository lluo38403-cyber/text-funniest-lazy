"""The Funniest Lazy One-Liner — make.fun bounty entry."""

import os

ENTRY = """I outsourced standing up to a Roomba, then billed myself for the supervision and called it a productive day."""


def main():
    if not ENTRY.strip():
        raise SystemExit("empty entry")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print(ENTRY)
    print("done:", target, f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
