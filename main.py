from pathlib import Path

# Last-cookie excuse, probate mechanism. Grandma put his name
# on the cookie in her will, so eating it was just probating
# early. Victim is whoever saved the cookie, actor is Grandma's
# estate planning, consequence is the theft becomes inheritance,
# unlike the houseplant-will line or the fridge confession, which
# borrow another character's voice; this one cites a document.
LINE = (
    "Grandma put my name on that cookie in her will. I was "
    "just probating early."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must fit the cap")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "probating" not in LINE:
        raise ValueError("the legal punch is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
