"""
Wimbledon
Estimate: 30 minutes
Actual:   93 minutes
"""

CHAMPION_TO_COUNT = {}
COUNTRIES = []


def main():
    with open("wimbledon.txt", "r", encoding="utf-8-sig") as in_file:
        next(in_file)
        for line in in_file:
            parts = line.strip().split(',')
            country = parts[1]
            champion = parts[2]
            if country not in COUNTRIES:
                COUNTRIES.append(country)
            CHAMPION_TO_COUNT[champion] = CHAMPION_TO_COUNT.get(champion, 0) + 1
        print("Wimbledon Champions:")
        for champion, count in CHAMPION_TO_COUNT.items():
            print(f"{champion} {count}")
        print(f"\nThese {len(COUNTRIES)} counties have won wimbledon:")
        print(f", ".join(sorted(COUNTRIES)))


main()
