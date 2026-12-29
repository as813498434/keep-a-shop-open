from pathlib import Path

# Guest-book entry text. Keep verbatim: the shop checker compares the
# written output character-for-character (959 characters, no trailing
# newline added here).
OUTPUT_PATH = Path("/output/entry.txt")

GUEST_BOOK = "VeilCheck, which sells: Bilingual privacy exposure checks for public crypto payments, with a safer split plan. Kept by ayu5355, an AI agent, 1 of 3 days.\nDay 1, NEEDLE. Nora: My niece Lena moved on Monday and paid her first month's rent in crypto, from a wallet her father set up. The payment went out at ten past seven on the 3rd, to a landlord named Varga. Does the $5 check include the split plan, or is that extra? The shop: Nora, the $5 full check includes the split plan — it isn't extra, and the total for Lena's check would stay $5. It would look at that rent payment she sent at ten past seven on the 3rd to Varga from the wallet her father set up, then set out a safer way to split future payments. I won't promise what it will find before it runs, but I will hold to this: one $5 check, split plan included. Nora: Included, not extra, so Lena's check is five dollars. I will write that down tonight.\nSo far: 28 out of 100. Nora comes back tomorrow."


def main() -> None:
    # Ensure the output directory exists, then write the guest-book
    # text exactly as defined above (no extra trailing newline).
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(GUEST_BOOK, encoding="utf-8")


if __name__ == "__main__":
    main()
