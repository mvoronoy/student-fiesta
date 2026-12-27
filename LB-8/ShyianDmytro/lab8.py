import csv


def read_csv(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["longitude"] is not None:
                rows.append(row)
    return rows


def key(row):
    return (row["name"], row["latitude"], row["longitude"])


def join(rows1, rows2):
    index = {}
    for row in rows2:
        index[key(row)] = row
    result = []
    for row in rows1:
        if key(row) in index:
            result.append((row, index[key(row)]))
    return result


def union(rows1, rows2):
    result = []
    seen = set()
    for row in rows1 + rows2:
        if key(row) not in seen:
            seen.add(key(row))
            result.append(row)
    return result


def not_in(rows1, rows2):
    keys2 = set()
    for row in rows2:
        keys2.add(key(row))
    result = []
    for row in rows1:
        if key(row) not in keys2:
            result.append(row)
    return result


def group_by(rows, column):
    groups = {}
    for row in rows:
        value = row[column].strip()
        if value not in groups:
            groups[value] = []
        groups[value].append((row["latitude"], row["longitude"]))
    return groups


rows1 = read_csv("Barcelona1.csv")
rows2 = read_csv("Barcelona2.csv")
print("Barcelona1:", len(rows1), "рядків")
print("Barcelona2:", len(rows2), "рядків")

joined = join(rows1, rows2)
print("\nJOIN:", len(joined))
for r1, r2 in joined[:5]:
    print(" ", r1["id"], r2["listing_url"], r1["name"], r1["latitude"], r1["longitude"])

united = union(rows1, rows2)
print("\nUNION:", len(united))
for row in united[:5]:
    print(" ", row["name"], row["latitude"], row["longitude"])

missing = not_in(rows1, rows2)
print("\nNOT-IN:", len(missing))
for row in missing[:5]:
    print(" ", row["id"], row["name"], row["latitude"], row["longitude"])

groups = group_by(rows1, "zipcode")
print("\nGROUP BY zipcode:", len(groups), "груп")
for zipcode in sorted(groups):
    print(f"\n{zipcode or '(порожній)'}: {len(groups[zipcode])}")
    for lat, lon in groups[zipcode]:
        print(f"  {lat}, {lon}")