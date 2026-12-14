import os

LINE = "Honestly, it's been '90% done' since Tuesday because I was afraid the last 10% would show the first 90% was wrong — and it did."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
