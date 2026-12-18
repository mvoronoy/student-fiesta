import csv
from pathlib import Path
from time import perf_counter


def find_csv(base_dir: Path, expected_name: str) -> Path | None:
    direct = base_dir / expected_name
    if direct.exists():
        return direct
    target = expected_name.lower()
    for item in base_dir.iterdir():
        if item.is_file() and item.name.lower() == target:
            return item
    return None


def load_csv(filepath: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    with filepath.open("r", encoding="utf-8-sig", newline="") as file:
        sample = file.readline()
        delimiter = ";" if sample.count(";") > sample.count(",") else ","
        file.seek(0)
        reader = csv.DictReader(file, delimiter=delimiter)
        for raw_row in reader:
            row = {
                key.strip(): (value or "").strip()
                for key, value in raw_row.items()
                if key is not None
            }
            if any(row.values()):
                rows.append(row)
    return rows


def normalize_coord(value: str) -> str:
    value = value.strip()
    if not value:
        return ""
    try:
        num = float(value)
        if num == 0.0:
            num = 0.0
        return str(num)
    except ValueError:
        return value


def make_key(row: dict[str, str]) -> tuple[str, str, str]:
    return (
        row.get("name", ""),
        normalize_coord(row.get("latitude", "")),
        normalize_coord(row.get("longitude", "")),
    )


def build_index(
    rows: list[dict[str, str]],
) -> dict[tuple[str, str, str], list[dict[str, str]]]:
    index: dict[tuple[str, str, str], list[dict[str, str]]] = {}
    for row in rows:
        index.setdefault(make_key(row), []).append(row)
    return index


def custom_join(
    left_rows: list[dict[str, str]],
    right_index: dict[tuple[str, str, str], list[dict[str, str]]],
) -> list[dict[str, str]]:
    result: list[dict[str, str]] = []
    for left in left_rows:
        matches = right_index.get(make_key(left))
        if matches:
            for right in matches:
                result.append({
                    "id": left.get("id", ""),
                    "listing_url": right.get("listing_url", ""),
                    "name": left.get("name", ""),
                    "zipcode": left.get("zipcode", "") or right.get("zipcode", ""),
                    "smart_location": left.get("smart_location", "") or right.get("smart_location", ""),
                    "country": left.get("country", "") or right.get("country", ""),
                    "latitude": left.get("latitude", ""),
                    "longitude": left.get("longitude", ""),
                })
    return result


def custom_union(
    left_rows: list[dict[str, str]],
    right_rows: list[dict[str, str]],
) -> list[dict[str, str]]:
    merged: dict[tuple[str, str, str], dict[str, str]] = {}

    for row in left_rows:
        key = make_key(row)
        if key not in merged:
            merged[key] = {
                "id": row.get("id", ""),
                "listing_url": "",
                "name": row.get("name", ""),
                "zipcode": row.get("zipcode", ""),
                "smart_location": row.get("smart_location", ""),
                "country": row.get("country", ""),
                "latitude": row.get("latitude", ""),
                "longitude": row.get("longitude", ""),
            }

    for row in right_rows:
        key = make_key(row)
        if key not in merged:
            merged[key] = {
                "id": "",
                "listing_url": row.get("listing_url", ""),
                "name": row.get("name", ""),
                "zipcode": row.get("zipcode", ""),
                "smart_location": row.get("smart_location", ""),
                "country": row.get("country", ""),
                "latitude": row.get("latitude", ""),
                "longitude": row.get("longitude", ""),
            }
        else:
            target = merged[key]
            if not target["listing_url"]:
                target["listing_url"] = row.get("listing_url", "")
            if not target["zipcode"]:
                target["zipcode"] = row.get("zipcode", "")
            if not target["smart_location"]:
                target["smart_location"] = row.get("smart_location", "")
            if not target["country"]:
                target["country"] = row.get("country", "")

    return list(merged.values())


def custom_not_in(
    left_rows: list[dict[str, str]],
    right_index: dict[tuple[str, str, str], list[dict[str, str]]],
) -> list[dict[str, str]]:
    return [row for row in left_rows if make_key(row) not in right_index]


def custom_group_by_zipcode(
    rows: list[dict[str, str]],
) -> dict[str, set[tuple[str, str]]]:
    groups: dict[str, set[tuple[str, str]]] = {}
    for row in rows:
        zipcode = row.get("zipcode", "") or "(без індексу)"
        coords = (
            normalize_coord(row.get("latitude", "")),
            normalize_coord(row.get("longitude", "")),
        )
        groups.setdefault(zipcode, set()).add(coords)
    return groups


def print_preview(title: str, rows: list[dict[str, str]], limit: int = 5) -> None:
    print(f"\n{title}: {len(rows)} рядків (показано перші {min(limit, len(rows))})")
    for row in rows[:limit]:
        print(" ", row)


def print_groups(
    groups: dict[str, set[tuple[str, str]]],
    max_groups: int | None = None,
    max_coords_per_group: int | None = None,
) -> None:
    sorted_zipcodes = sorted(groups)
    shown_zipcodes = (
        sorted_zipcodes if max_groups is None else sorted_zipcodes[:max_groups]
    )
    print(
        f"\nGROUP BY zipcode (унікальних індексів: {len(groups)}, "
        f"показано: {len(shown_zipcodes)})"
    )
    for zipcode in shown_zipcodes:
        coords_list = sorted(groups[zipcode])
        shown_coords = (
            coords_list
            if max_coords_per_group is None
            else coords_list[:max_coords_per_group]
        )
        print(f"\nzipcode: {zipcode} (унікальних координат: {len(coords_list)})")
        for lat, lon in shown_coords:
            print(f"  ({lat}, {lon})")
        if len(shown_coords) < len(coords_list):
            print(f"  ... ще {len(coords_list) - len(shown_coords)}")


def main() -> None:
    base_dir = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    file1 = find_csv(base_dir, "Barcelona1.csv")
    file2 = find_csv(base_dir, "Barcelona2.csv")

    if file1 is None or file2 is None:
        available = sorted(p.name for p in base_dir.iterdir() if p.suffix.lower() == ".csv")
        print(f"Покладіть Barcelona1.csv та Barcelona2.csv у теку: {base_dir}")
        print(f"Знайдені CSV-файли: {available or 'немає'}")
        return

    t0 = perf_counter()
    barcelona1 = load_csv(file1)
    barcelona2 = load_csv(file2)
    t_load = perf_counter() - t0

    print(f"Використано файли: {file1.name}, {file2.name}")
    print(f"Завантажено {file1.name}: {len(barcelona1)} рядків")
    print(f"Завантажено {file2.name}: {len(barcelona2)} рядків")
    print(f"Час читання: {t_load:.4f} с")

    t1 = perf_counter()
    b2_index = build_index(barcelona2)
    joined = custom_join(barcelona1, b2_index)
    unioned = custom_union(barcelona1, barcelona2)
    not_in = custom_not_in(barcelona1, b2_index)
    t_sets = perf_counter() - t1

    print_preview("JOIN (Barcelona1 ⋈ Barcelona2)", joined)
    print_preview("UNION (унікальні по name+latitude+longitude)", unioned)
    print_preview("NOT-IN (Barcelona1 \\ Barcelona2)", not_in)
    print(f"\nЧас JOIN / UNION / NOT-IN: {t_sets:.4f} с")

    t2 = perf_counter()
    grouped = custom_group_by_zipcode(barcelona1)
    t_group = perf_counter() - t2

    print(f"Час GROUP BY: {t_group:.4f} с")
    print_groups(grouped, max_groups=None, max_coords_per_group=None)


if __name__ == "__main__":
    main()