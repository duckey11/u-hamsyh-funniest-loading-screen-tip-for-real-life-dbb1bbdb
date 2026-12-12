import os

TIP = (
    "Tip: Daniel's life bar hit 99% in 2021 and froze there, because he "
    "rehearses his coffee order in the car, then blanks and orders tea."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TIP + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
