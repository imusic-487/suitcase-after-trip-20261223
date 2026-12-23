import os

LINE = "You sat on me to close me, called me overweight, then left me by the door for a week like I chose the souvenirs."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
