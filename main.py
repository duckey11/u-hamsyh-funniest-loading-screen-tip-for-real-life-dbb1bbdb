import os

LINE = "Tip: Dimas chases his sister's reply since 7:04am in the family group chat, typing one to her still-unplayed 7-minute voice note; he's the loading screen."


def main():
    if not os.path.isdir("/output"):
        os.makedirs("/output", mode=0o755)
        os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
