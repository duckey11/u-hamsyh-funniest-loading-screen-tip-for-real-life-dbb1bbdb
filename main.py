import os

ENTRY = "Tip: Fajar, never accept the 'just grab milk' side quest; it unlocks the detergent aisle, a neighbor's roof-leak story, and 9:47pm checkout juggling three bags."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
