from pathlib import Path

# Last-cookie excuse, receipt-chain mechanism. The cookie
# slot was already sold and the receipt kept, so eating it
# was collecting someone else's order. Actor seller, victim
# whoever saved it, consequence receipt #8841 paid.
LINE = (
    "I sold that cookie to the neighbor, receipt #8841. "
    "Eating it was just collecting his order."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "receipt" not in LINE:
        raise ValueError("the receipt is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
