import csv


FILE1 = "Barcelona1.csv"
FILE2 = "Barcelona2.csv"


def load_csv(filename):

    with open(filename, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def make_key(row):

    return (row["name"], row["latitude"], row["longitude"])


def my_join(rows1, rows2):

    index2 = {}
    for row in rows2:
        key = make_key(row)
        index2.setdefault(key, []).append(row)

    result = []
    for row1 in rows1:
        key = make_key(row1)
        if key in index2:
            for row2 in index2[key]:
                result.append((row1, row2))
    return result


def my_union(rows1, rows2):

    result = []
    seen = set()

    for row in rows1:
        key = make_key(row)
        if key not in seen:
            seen.add(key)
            result.append(row)

    for row in rows2:
        key = make_key(row)
        if key not in seen:
            seen.add(key)
            result.append(row)

    return result


def my_not_in(rows1, rows2):

    keys2 = set()
    for row in rows2:
        keys2.add(make_key(row))

    result = []
    for row in rows1:
        if make_key(row) not in keys2:
            result.append(row)
    return result


def my_group_by_zipcode(rows):

    groups = {}

    for row in rows:
        zipcode = row["zipcode"]
        coordinates = (row["latitude"], row["longitude"])

        if zipcode not in groups:
            groups[zipcode] = set()

        groups[zipcode].add(coordinates)

    return groups


def save_rows(filename, rows):

    if not rows:
        print(f"{filename}: немає записів для збереження.")
        return

    fieldnames = list(rows[0].keys())
    with open(filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    rows1 = load_csv(FILE1)
    rows2 = load_csv(FILE2)

    joined = my_join(rows1, rows2)
    unioned = my_union(rows1, rows2)
    not_in = my_not_in(rows1, rows2)
    grouped = my_group_by_zipcode(rows1)

    print("Кількість рядків Barcelona1:", len(rows1))
    print("Кількість рядків Barcelona2:", len(rows2))
    print("JOIN — кількість пар збіжних записів:", len(joined))
    print("UNION — кількість унікальних записів:", len(unioned))
    print("NOT-IN — кількість записів лише з Barcelona1:", len(not_in))
    print("GROUP BY — кількість різних zipcode:", len(grouped))

    save_rows("JOIN.csv", [
        {**row1, **row2} for row1, row2 in joined
    ])
    save_rows("UNION.csv", unioned)
    save_rows("NOT-IN.csv", not_in)

    print("\\nGROUP BY zipcode та координати:")
    for zipcode in sorted(grouped):
        print(f"{zipcode}:")
        for latitude, longitude in sorted(grouped[zipcode]):
            print(f"  latitude={latitude}, longitude={longitude}")


if __name__ == "__main__":
    main()
