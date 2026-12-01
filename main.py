import os


def main():
    entry = (
        "I missed standup because my two-year-old Milo answered the "
        "standup call, told the team I was \"in the toilet forever,\" and hung "
        "up before I could grab it, then hid the phone in the laundry basket."
    )
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
