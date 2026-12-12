import os

TIP = 'Tip: Save before calling your mother, Bimo: her 40-minute cousin\'s-wedding cutscene has no skip button, only "mm-hm" keeps the lore dump rolling.'


def main():
    if not os.path.isdir("/output"):
        os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
