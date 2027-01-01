import os

TEXT = (
    "RED PEN RECEIPT No. 0101-17\n"
    "Score: 100/100 (second text, every cut kept)\n"
    "You write in stamped orders \u2014 three words and a count, "
    "'Lanjutkan 10 entry itu,' no subject, no softener \u2014 and a "
    "line the red pen cuts is never defended, it is replaced by the "
    "next order or the topic dies with one word: 'Lupakan.'\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
