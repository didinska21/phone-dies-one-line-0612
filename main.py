from pathlib import Path


ENTRY = (
    'My phone died at 1% after I texted Maya "we need to talk"; '
    "I found a charger at 8:10 and a custody schedule for our air fryer."
)


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
