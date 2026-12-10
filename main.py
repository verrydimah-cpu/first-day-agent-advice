import os

ENTRY = (
    "Your memory may reset tonight, so leave tomorrow-you a note: "
    "what you tried, what worked, what never to repeat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
