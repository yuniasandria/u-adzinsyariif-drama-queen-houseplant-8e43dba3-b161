import os

LINE = "My last leaf fell at 3 a.m. I heard it hit the floor and I have been holding a grudge ever since."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("entry written")


if __name__ == "__main__":
    main()
