from pathlib import Path

# Cat out-of-office contingency, different cluster from acting
# manager: the cat has delegated everything to the cactus,
# which has already updated its will in response.
LINE = (
    "Out of office: I have promoted the houseplant. All complaints "
    "now go through the cactus."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("one trimmed line")
    if "cactus" not in LINE or "complaints" not in LINE:
        raise ValueError("the cactus delegation is the joke")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
