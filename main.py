import os

LINE = (
    "It's Monday and nobody emptied my grounds drawer since Thursday, "
    "so I'm brewing through a tiny landfill of your choices."
)


def main() -> None:
    for d in ("/output", "output"):
        try:
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
