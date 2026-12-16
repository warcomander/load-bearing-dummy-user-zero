import os

ENTRY = "Sorry — the dummy user 0 I created 'for now' owns 41,208 invoices and our best payment history; deleting my workaround fires finance's favorite customer."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
