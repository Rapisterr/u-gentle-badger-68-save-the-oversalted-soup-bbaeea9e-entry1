import os

PLAN = """1. Ladle half the soup into a jug; chill it for tomorrow's stock, nothing wasted.
2. Replace it with the same amount of boiling water plus 400g frozen peas and carrots.
3. Simmer 8 minutes, until the vegetables are tender.
4. Stir in 2 tablespoons lemon juice, 2 tablespoons olive oil and black pepper; taste, add more water a splash at a time if needed.
Why: halving and diluting halves the salt, while acid and fat soften what remains."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
