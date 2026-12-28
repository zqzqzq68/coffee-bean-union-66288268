"""Write one coffee-machine excuse for a slow Monday morning."""

import os

LINE = (
    "I would hurry, but the beans unionised at dawn and my grinder "
    "is their shop steward, so Monday drips at decaf speed until "
    "hazard pay clears."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
