"""GROUP BY zipcode для Barcelona1.csv (без Pandas)."""
from join_union_notin import BASE, load_csv


def group_by(rows, column):
    """Групує стрічки за значенням колонки за один прохід."""
    groups = {}
    for row in rows:
        key = (row[column] or "").strip() or "(не вказано)"
        groups.setdefault(key, []).append(row)
    return groups


def main():
    groups = group_by(load_csv(BASE / "Barcelona1.csv"), "zipcode")
    for zipcode in sorted(groups):
        print(f"\nzipcode: {zipcode} (записів: {len(groups[zipcode])})")
        for row in groups[zipcode]:
            print(f"    latitude={row['latitude']}, longitude={row['longitude']}")


if __name__ == "__main__":
    main()