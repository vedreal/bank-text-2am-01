"""2 A.M. Bank Text: One Liner - writes the entry text to /output/entry.txt."""
import os

# Winner of 7 scored candidates (see NOTES.md): alert format + account speaks
# in first person + specific amount/merchant/balance + "empty thing" turn.
ENTRY = (
    "ALERT 2:04 AM: $412.00 to eBay for a 'HAUNTED MIRROR.' Balance: $6.02. "
    "It's me, your account. Now I'm not the only empty thing in the house."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 179, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
