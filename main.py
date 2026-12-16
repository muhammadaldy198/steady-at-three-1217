import os

LINE = (
    "3 A.M. status: production is down, data is safe, coffee is deployed, "
    "and the fix is in the oven—not yet on the table."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
