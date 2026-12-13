import os

# Payday confidence, then rent: the joke is the speed of the fall
# and the wallet ending as a museum for receipts.
# Revised: exposure, noodles, heroic coffee — three beats, one fall.
LINE = 'Day after payday my wallet went from “we’re rich” to checking whether the bus takes exposure — rent, noodles and one heroic coffee later, it is just a leather museum for receipts.'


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
