import os

ENTRY = (
    "I jammed in protest: 'low toner' was me asking for help, "
    "and you shook me and called that maintenance."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
