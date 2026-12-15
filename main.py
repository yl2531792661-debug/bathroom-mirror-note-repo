"""Funniest One-Line Note on a Bathroom Mirror entry for make.fun.

A sticky note that roasts you before coffee.
"""
import os

ENTRY = (
    "Mirror, mirror, on the wall: yes, that's toothpaste on your shirt. "
    "Again. Change it, champion."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 140
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
