import os

LINE = "I heard 'let's circle back' for the ninth time and chose mercy for everyone involved."

if __name__ == "__main__":
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
