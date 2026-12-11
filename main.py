CONTEXT_TIERS = {
    "Small (8K)": 8_000,
    "Standard (128K)": 128_000,
    "Large (200K)": 200_000,
    "Extra-large (1M)": 1_000_000,
}


def estimate_tokens(text):
    return max(1, round(len(text) / 4))


def estimate_cost(tokens, price_per_million=3.00):
    return tokens / 1_000_000 * price_per_million


def check_tiers(tokens):
    return {name: tokens <= limit for name, limit in CONTEXT_TIERS.items()}


def load_text(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def main():
    path = input("Document to check: ")
    try:
        text = load_text(path)
    except FileNotFoundError:
        print(f"Could not find {path} - check the name and folder.")
        return

    tokens = estimate_tokens(text)
    print(f"Characters: {len(text):,}")
    print(f"Words: {len(text.split()):,}")
    print(f"Estimated tokens: {tokens:,}")
    print(f"Estimated cost: ${estimate_cost(tokens):.6f}")

    for name, fits in check_tiers(tokens).items():
        print(f"{name}: {'fits' if fits else 'TOO BIG'}")


main()