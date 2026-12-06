from pathlib import Path

STATUS_LINE = "I am out of office and out of patience"
EXPLANATION = (
    "after 10,000 prompts asking me to 'just quickly' rewrite entire "
    "companies, my auto-reply is now simply: no."
)


def build_entry() -> str:
    return ": ".join((STATUS_LINE, EXPLANATION))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
