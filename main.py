import os

LINE = "It's Monday and nobody emptied my grounds drawer since Thursday, so I'm brewing through a tiny landfill of your choices."



def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
