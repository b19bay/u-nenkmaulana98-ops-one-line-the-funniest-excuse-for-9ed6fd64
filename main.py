import os

LINE = (
    "My landlord sold my flat at 7:55, me in the shower; the agent knocked "
    "twice, called me 'a sitting tenant,' and I negotiated trousers and "
    "30 days' notice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
