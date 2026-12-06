import os

ENTRY = "By December 2027, AI agents will custody 1 million BTC, settle $10B of compute bills in Bitcoin, and push Bitcoin above $300,000 as machine money."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
