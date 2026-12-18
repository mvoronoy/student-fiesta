import argparse
import csv
import os

DIR = os.path.dirname(os.path.abspath(__file__))

COMMON_COLUMNS = ["name", "zipcode", "smart_location", "country",
                  "latitude", "longitude"]


def load_csv(filename):
    """Завантажує CSV у пам'ять як список словників."""
    path = os.path.join(DIR, filename)
    with open(path, mode="r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def value(row, column):
    """Значення колонки без пробілів по краях ('' якщо його немає)."""
    return (row.get(column) or "").strip()


def key_of(row):
    """Ключ порівняння рядків: name + latitude + longitude."""
    return (value(row, "name"), value(row, "latitude"), value(row, "longitude"))


def write_csv(filename, columns, rows):
    path = os.path.join(DIR, filename)
    with open(path, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
# JOIN: рядки, де name + latitude + longitude є в обох файлах
def join(file1, file2):
    # hash join: один раз індексуємо file2 за ключем -> O(n + m)
    index2 = {}
    for row in file2:
        index2.setdefault(key_of(row), []).append(row)

    result = []
    for row1 in file1:
        for row2 in index2.get(key_of(row1), []):
            result.append({
                "id": value(row1, "id"),
                "name": value(row1, "name"),
                "latitude": value(row1, "latitude"),
                "longitude": value(row1, "longitude"),
                "zipcode_file1": value(row1, "zipcode"),
                "zipcode_file2": value(row2, "zipcode"),
            })
    return result
# UNION: усі рядки з обох файлів, збіги (за ключем) - лише один раз
def union(file1, file2):
    seen = set()
    result = []
    for row in file1 + file2:
        key = key_of(row)
        if key not in seen:
            seen.add(key)
            result.append(row)
    return result
# NOT IN: рядки Barcelona1.csv, яких немає в Barcelona2.csv
def not_in(file1, file2):
    keys2 = {key_of(row) for row in file2}
    return [row for row in file1 if key_of(row) not in keys2]
# GROUP BY zipcode: для кожного індексу - унікальні (latitude, longitude)
def group_by_zipcode(file1):
    groups = {}
    for row in file1:
        zipcode = value(row, "zipcode") or "(без індексу)"
        coords = (value(row, "latitude"), value(row, "longitude"))
        # dict як "впорядкована множина": перевірка наявності за O(1)
        groups.setdefault(zipcode, {})[coords] = None
    return groups


def show(title, rows, saved_to=None):
    """Друкує кількість рядків і перші 3 приклади."""
    print(f"{title}: {len(rows)} рядків")
    for row in rows[:3]:
        print("  ", {k: v for k, v in row.items() if v})
    if saved_to:
        print(f"   -> {saved_to}")


def main():
    parser = argparse.ArgumentParser(description="LB-8")
    parser.add_argument("--save", action="store_true",
                        help="додатково записати результати у файли")
    args = parser.parse_args()

    file1 = load_csv("Barcelona1.csv")
    file2 = load_csv("Barcelona2.csv")
    print(f"Завантажено рядків у file1: {len(file1)}, у file2: {len(file2)}\n")

    # 1. JOIN
    joined = join(file1, file2)
    print("1. JOIN результат")
    print(f"Знайдено спільних записів: {len(joined)}")
    for row in joined[:3]:
        print(row)
    print()

    # 2. UNION
    united = union(file1, file2)
    print("2. UNION результат")
    print(f"Загальна кількість унікальних комбінацій: {len(united)}")
    print()

    # 3. NOT IN
    missing = not_in(file1, file2)
    print("3. NOT IN результат")
    print(f"Кількість записів з file1, яких немає в file2: {len(missing)}")
    print()

    # 4. GROUP BY
    groups = group_by_zipcode(file1)
    print("4. GROUP BY результат")
    print(f"Всього унікальних поштових індексів: {len(groups)}")
    for zipcode in sorted(groups)[:5]:
        print(f"Zip Code: {zipcode} -> Кількість унікальних координат: "
              f"{len(groups[zipcode])}")

    # Запис у файли лише за ключем --save
    if args.save:
        write_csv("result_join.csv",
                  ["id", "name", "latitude", "longitude",
                   "zipcode_file1", "zipcode_file2"], joined)
        write_csv("result_union.csv", COMMON_COLUMNS, united)
        write_csv("result_not_in.csv", ["id"] + COMMON_COLUMNS, missing)
        with open(os.path.join(DIR, "result_group_by.txt"), "w",
                  encoding="utf-8") as f:
            for zipcode in sorted(groups):
                f.write(f"{zipcode}\n")
                for lat, lon in groups[zipcode]:
                    f.write(f"  {lat}, {lon}\n")


if __name__ == "__main__":
    main()