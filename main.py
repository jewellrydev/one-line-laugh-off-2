import os

LINE = "Grandma Rosa, 82, asked Siri for bingo numbers, got 7 dating matches instead, and whispered: 'Delete my search history — but keep Harold's number.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
