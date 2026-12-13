import os

# Wallet-after-payday entry, written for the one-honest-line bounty.
# Structure: rich on Friday, receipt museum by Saturday night.
# The bus taking exposure is the detail that sells the fall.
# Revision: kept the line, tightened the framing above it.
LINE = (
    "Day after payday my wallet went from \u201cwe\u2019re rich\u201d to checking "
    "whether the bus takes exposure \u2014 rent, noodles and one heroic "
    "coffee later, it is just a leather museum for receipts."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
