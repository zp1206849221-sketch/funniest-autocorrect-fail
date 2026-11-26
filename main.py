import os

LINE = "Hi Mrs. Carter, just so you know I'm deathly allergic to penis, so please don't serve any at dinner tonight."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
