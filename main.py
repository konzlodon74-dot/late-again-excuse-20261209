import os

EXCUSE = "Sorry I'm late: my alarm snoozed me, my shoes hid, and my bed demanded a five-minute hearing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
