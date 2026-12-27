import os

LINE = "Mr. Brightside: 'coming out of my cage' hits and suddenly I'm performing like the houseplant paid for front-row seats."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
