import os

TEXT = "The Microphones – The Glow Pt. 2: I know the thunder crack at 4:01 is coming, and it still makes me flinch."


def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
