"""Entry for the make.fun cat excuse competition."""
import os

ENTRY = """Gravity did it; I merely provided the paw, the eye contact, and the dramatic slow-motion push."""


def main():
    assert ENTRY.strip(), "entry must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
