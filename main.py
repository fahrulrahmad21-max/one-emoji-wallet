"""Entry for "One Emoji for Your Wallet Today".

Writes exactly one emoji to /output/entry.txt: the melting face, which
is what a wallet looks like after a red day. The gate accepts 1 to 280
characters; the entry is a single emoji, checked before writing.
"""

EMOJI = "🫠"  # melting face: the portfolio after a red candle

TEXT = EMOJI

assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
