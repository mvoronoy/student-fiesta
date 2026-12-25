
import csv
from pathlib import Path

FOLDER = Path(__file__).parent
KEY = ("name", "latitude", "longitude")


# Reading CSV files
def load_csv(filename):
    rows = []

    with open(FOLDER / filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["name"] = row["name"].strip()
                row["latitude"] = float(row["latitude"])
                row["longitude"] = float(row["longitude"])
                rows.append(row)
            except (ValueError, TypeError, KeyError):
                continue

    print(f"{filename}: {len(rows)} records loaded")
    return rows


# Creating a key for comparing records
def get_key(row):
    return tuple(row[col] for col in KEY)


# JOIN
def my_join(first, second):
    index = {}

    for row in second:
        index.setdefault(get_key(row), []).append(row)

    return [
        (a, b)
        for a in first
        for b in index.get(get_key(a), [])
    ]


# UNION
def my_union(first, second):
    result = {}

    for row in first + second:
        result.setdefault(get_key(row), row)

    return list(result.values())


# NOT-IN
def my_not_in(first, second):
    second_keys = {get_key(row) for row in second}

    return [row for row in first if get_key(row) not in second_keys]


# GROUP BY
def my_group_by(rows):
    groups = {}

    for row in rows:
        zipcode = row["zipcode"]
        coordinates = (row["latitude"], row["longitude"])

        groups.setdefault(zipcode, set()).add(coordinates)

    return groups


# Main program
def main():
    first = load_csv("Barcelona1.csv")
    second = load_csv("Barcelona2.csv")

    print("\n========== JOIN ==========")
    joined = my_join(first, second)
    print("Matching records:", len(joined))

    for a, b in joined[:5]:
        print(a.get("id"), b.get("listing_url"), a["name"])

    print("\n========== UNION ==========")
    united = my_union(first, second)
    print("Unique records:", len(united))

    for row in united[:5]:
        print(row["name"], row["latitude"], row["longitude"])

    print("\n========== NOT-IN ==========")
    missing = my_not_in(first, second)
    print("Records only in Barcelona1:", len(missing))

    for row in missing[:5]:
        print(row.get("id"), row["name"])

    print("\n========== GROUP BY ==========")
    groups = my_group_by(first)

    for zipcode, coordinates in sorted(groups.items()):
        print(f"\nZipcode: {zipcode}")

        for latitude, longitude in sorted(coordinates)[:5]:
            print(f"  {latitude}, {longitude}")

    print("\n========== SUMMARY ==========")
    print("Barcelona1:", len(first))
    print("Barcelona2:", len(second))
    print("JOIN:", len(joined))
    print("UNION:", len(united))
    print("NOT-IN:", len(missing))
    print("GROUP BY:", len(groups))


if __name__ == "__main__":
    main()
