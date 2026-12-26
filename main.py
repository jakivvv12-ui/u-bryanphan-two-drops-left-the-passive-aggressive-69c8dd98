import os

TEXT = (
    "Thanks for leaving two drops: enough to prove coffee existed, "
    "not enough to drink. Your generosity will be remembered. - The Pot"
)


def main():
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 180
    out = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
