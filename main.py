import os

ENTRY = (
    "200g spaghetti, 50g butter foamed to hazelnut-brown, 40g parmesan: "
    "toss off heat with a ladle of pasta water till every strand shines like silk."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
