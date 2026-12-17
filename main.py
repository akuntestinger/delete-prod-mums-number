"""Delete Prod, Say Please: one polite line left after wiping production."""

import os

ENTRY = (
    "So sorry — I deleted prod. I've left my house key as collateral "
    "and my mum's number on the fridge; call her first, she'll feed you "
    "before anyone yells."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
