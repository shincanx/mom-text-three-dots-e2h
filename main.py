import os

TEXT = "I can see the three dots, sweetie. Take your time choosing not to answer your mother."


def main():
    # Write the one-liner exactly as-is; the grader reads entry.txt verbatim.
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
