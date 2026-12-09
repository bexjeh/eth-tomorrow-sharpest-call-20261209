import os

# Call anchored 9 Dec 2026 ~07:12 WIB, live ETH $1,429.90 (CoinGecko, 24h -1.01%).
# Long call: invalidation $1,399.00 sits below the $1,400 round level, so a
# print through it breaks the thesis outright instead of merely bending it.
ENTRY = "ETH pushes higher tomorrow as November CPI, released Thursday 8:30am ET, prints flat with core at 0.2% on falling gasoline and pulls rate-cut bets forward. The call dies if ETH trades at $1,399.00."

def write_call():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    write_call()
