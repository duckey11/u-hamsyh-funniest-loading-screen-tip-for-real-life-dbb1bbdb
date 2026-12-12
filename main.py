import os

TIP = (
    "Tip: When Dr Patel asks questions with 2 tools in your mouth, "
    "blink once for yes, because nodding starts an accidental headbutt."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TIP + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
