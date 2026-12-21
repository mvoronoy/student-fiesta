"""JOIN / UNION / NOT-IN за ключем name + latitude + longitude (без Pandas)."""
import csv
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
COMMON = ["name", "zipcode", "smart_location", "country", "latitude", "longitude"]


def load_csv(path):
    """Читає CSV у список словників."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = {"name", "zipcode", "latitude", "longitude"} - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"У файлі {path} немає колонок: {', '.join(sorted(missing))}")
        return list(reader)


def normalize_coord(value):
    """'41.40' і '41.4' мають вважатися однаковими."""
    value = (value or "").strip()
    try:
        return float(value)
    except ValueError:
        return value


def make_key(row):
    return (
        (row["name"] or "").strip(),
        normalize_coord(row["latitude"]),
        normalize_coord(row["longitude"]),
    )


def build_index(rows):
    """Хеш-таблиця: ключ -> список стрічок з цим ключем."""
    index = {}
    for row in rows:
        index.setdefault(make_key(row), []).append(row)
    return index


def merge(first, second):
    """Об'єднує дві стрічки, порожні значення бере з другої."""
    result = dict(first)
    for column, value in second.items():
        if not result.get(column):
            result[column] = value
    return result


def join(left, right):
    """INNER JOIN: усі пари стрічок з однаковим ключем."""
    index = build_index(right)
    return [merge(l, r) for l in left for r in index.get(make_key(l), [])]


def union(left, right):
    """UNION: кожен ключ зустрічається в результаті лише один раз."""
    result = {}
    for row in left + right:
        key = make_key(row)
        result[key] = merge(result[key], row) if key in result else dict(row)
    return list(result.values())


def not_in(left, right):
    """Стрічки з left, яких немає в right."""
    keys = {make_key(row) for row in right}
    return [row for row in left if make_key(row) not in keys]


def save_csv(path, rows):
    columns = ["id", "listing_url"] + COMMON
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main():
    first = load_csv(BASE / "Barcelona1.csv")
    second = load_csv(BASE / "Barcelona2.csv")
    print(f"Barcelona1: {len(first)} стрічок, Barcelona2: {len(second)} стрічок")

    out = BASE / "results"
    out.mkdir(exist_ok=True)
    for title, filename, rows in (
        ("JOIN", "join.csv", join(first, second)),
        ("UNION", "union.csv", union(first, second)),
        ("NOT-IN", "not_in.csv", not_in(first, second)),
    ):
        save_csv(out / filename, rows)
        print(f"{title}: {len(rows)} стрічок -> results/{filename}")


if __name__ == "__main__":
    main()