import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE1 = HERE / "Barcelona1.csv"
FILE2 = HERE / "Barcelona2.csv"

def load_csv(path):
    """Завантажує CSV у список словників."""
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

def make_key(row):
    """Ключ збігу: name + latitude + longitude."""
    return (row["name"], row["latitude"], row["longitude"])

def write_csv(path, rows, fieldnames):
    with path.open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def custom_join(rows1, rows2):
    """
    INNER JOIN за трьома полями.
    Індекс другого набору дає змогу не перебирати його повністю для кожного рядка.
    Якщо ключ дублюється, повертаються всі відповідні пари.
    """
    index2 = defaultdict(list)
    for row2 in rows2:
        index2[make_key(row2)].append(row2)

    result = []
    for row1 in rows1:
        for row2 in index2.get(make_key(row1), []):
            result.append({
                "name": row1["name"],
                "latitude": row1["latitude"],
                "longitude": row1["longitude"],
                "id": row1.get("id", ""),
                "listing_url": row2.get("listing_url", ""),
                "zipcode_1": row1.get("zipcode", ""),
                "zipcode_2": row2.get("zipcode", ""),
                "smart_location_1": row1.get("smart_location", ""),
                "smart_location_2": row2.get("smart_location", ""),
                "country_1": row1.get("country", ""),
                "country_2": row2.get("country", ""),
            })
    return result

def custom_union(rows1, rows2):
    """
    UNION за ключем name + latitude + longitude.
    Кожен унікальний ключ з'являється один раз.
    Додаткові поля показують, у якому файлі знайдено запис.
    """
    result_by_key = {}

    for source, rows in (("Barcelona1", rows1), ("Barcelona2", rows2)):
        for row in rows:
            key = make_key(row)
            if key not in result_by_key:
                result_by_key[key] = {
                    "name": key[0],
                    "latitude": key[1],
                    "longitude": key[2],
                    "in_barcelona1": "",
                    "in_barcelona2": "",
                    "id": "",
                    "listing_url": "",
                    "zipcode": row.get("zipcode", ""),
                }
            result = result_by_key[key]
            result["in_" + source.lower()] = "yes"
            if row.get("id"):
                result["id"] = row["id"]
            if row.get("listing_url"):
                result["listing_url"] = row["listing_url"]

    return list(result_by_key.values())

def custom_not_in(rows1, rows2):
    """Повертає всі рядки першого файлу, ключів яких немає у другому."""
    keys2 = set()
    for row in rows2:
        keys2.add(make_key(row))

    result = []
    for row in rows1:
        if make_key(row) not in keys2:
            result.append(row)
    return result

def custom_group_by_zipcode(rows):
    """
    Групує записи за zipcode та збирає унікальні пари latitude/longitude.
    Це власна реалізація через словник, без pandas та SQL GROUP BY.
    """
    groups = {}
    for row in rows:
        zipcode = row.get("zipcode", "")
        if zipcode not in groups:
            groups[zipcode] = set()
        groups[zipcode].add((row["latitude"], row["longitude"]))

    result = []
    for zipcode, coordinates in groups.items():
        for latitude, longitude in sorted(coordinates):
            result.append({
                "zipcode": zipcode,
                "latitude": latitude,
                "longitude": longitude,
            })
    return result

def main():
    rows1 = load_csv(FILE1)
    rows2 = load_csv(FILE2)

    joined = custom_join(rows1, rows2)
    unioned = custom_union(rows1, rows2)
    not_in = custom_not_in(rows1, rows2)
    grouped = custom_group_by_zipcode(rows1)

    write_csv(HERE / "join.csv", joined, [
        "name", "latitude", "longitude", "id", "listing_url",
        "zipcode_1", "zipcode_2", "smart_location_1",
        "smart_location_2", "country_1", "country_2"
    ])
    write_csv(HERE / "union.csv", unioned, [
        "name", "latitude", "longitude", "in_barcelona1",
        "in_barcelona2", "id", "listing_url", "zipcode"
    ])
    write_csv(HERE / "not_in.csv", not_in, list(rows1[0].keys()))
    write_csv(HERE / "group_by_zipcode.csv", grouped, [
        "zipcode", "latitude", "longitude"
    ])

    print(f"Barcelona1: {len(rows1)} рядків")
    print(f"Barcelona2: {len(rows2)} рядків")
    print(f"JOIN: {len(joined)} рядків")
    print(f"UNION: {len(unioned)} унікальних ключів")
    print(f"NOT-IN (Barcelona1 без відповідника в Barcelona2): {len(not_in)} рядків")
    print(f"GROUP BY: {len(grouped)} пар zipcode/latitude/longitude")
    print("Створено join.csv, union.csv, not_in.csv, group_by_zipcode.csv")

if __name__ == "__main__":
    main()
