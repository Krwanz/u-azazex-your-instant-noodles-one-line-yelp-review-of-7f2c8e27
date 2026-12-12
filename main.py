import os

LINE = "★★☆☆☆ 2:07 a.m., one sock on, he boils me while his 6:30 alarm watches. Loyal regular, awful life choices — I'm not dinner, I'm his sleep schedule's alibi."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
