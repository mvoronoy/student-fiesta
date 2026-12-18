import random
from pathlib import Path
from statistics import mean


SEED = 42
NUM_RUNS = 100_000
HONEST_QUEUE_LEN = 7
CHEATER_POSITION = 1

TAKE_CHECK_RANGE = (4.0, 6.0)
INSUFFICIENT_PROB = 0.10
EXTRA_PAY_RANGE = (4.0, 6.0)
GIVE_ITEM_RANGE = (2.0, 6.0)
CHANGE_PROB = 0.50
GIVE_CHANGE_RANGE = (3.0, 7.0)

CHEATER_OVERPAY_PROB = 0.50
SAY_KEEP_CHANGE_RANGE = (0.5, 1.5)


def simulate_honest_customer(rng: random.Random) -> float:
    duration = rng.uniform(*TAKE_CHECK_RANGE)
    if rng.random() < INSUFFICIENT_PROB:
        duration += rng.uniform(*EXTRA_PAY_RANGE)
    duration += rng.uniform(*GIVE_ITEM_RANGE)
    if rng.random() < CHANGE_PROB:
        duration += rng.uniform(*GIVE_CHANGE_RANGE)
    return duration


def simulate_cheater(rng: random.Random) -> float:
    duration = rng.uniform(*TAKE_CHECK_RANGE)
    duration += rng.uniform(*GIVE_ITEM_RANGE)
    if rng.random() < CHEATER_OVERPAY_PROB:
        duration += rng.uniform(*SAY_KEEP_CHANGE_RANGE)
    return duration


def simulate_queue(
    rng: random.Random,
    honest_count: int,
    include_cheater: bool,
    cheater_pos: int,
) -> tuple[float, float, float]:
    customers: list[tuple[float, bool]] = [
        (simulate_honest_customer(rng), False) for _ in range(honest_count)
    ]
    if include_cheater:
        insert_idx = max(0, min(cheater_pos, len(customers)))
        customers.insert(insert_idx, (simulate_cheater(rng), True))

    elapsed = 0.0
    wait_all: list[float] = []
    wait_honest: list[float] = []

    for service_time, is_cheater in customers:
        wait_all.append(elapsed)
        if not is_cheater:
            wait_honest.append(elapsed)
        elapsed += service_time

    return elapsed, mean(wait_all), mean(wait_honest)


def main() -> None:
    rng = random.Random(SEED)

    h_totals: list[float] = []
    h_waits: list[float] = []
    c_totals: list[float] = []
    c_waits_all: list[float] = []
    c_waits_honest: list[float] = []

    for _ in range(NUM_RUNS):
        h_tot, h_wq, _ = simulate_queue(
            rng, HONEST_QUEUE_LEN, include_cheater=False, cheater_pos=CHEATER_POSITION
        )
        h_totals.append(h_tot)
        h_waits.append(h_wq)

        c_tot, c_wq_all, c_wq_h = simulate_queue(
            rng, HONEST_QUEUE_LEN, include_cheater=True, cheater_pos=CHEATER_POSITION
        )
        c_totals.append(c_tot)
        c_waits_all.append(c_wq_all)
        c_waits_honest.append(c_wq_h)

    h_tot_avg = mean(h_totals)
    h_wq_avg = mean(h_waits)
    c_tot_avg = mean(c_totals)
    c_wq_all_avg = mean(c_waits_all)
    c_wq_h_avg = mean(c_waits_honest)

    tot_diff = c_tot_avg - h_tot_avg
    wq_all_diff = c_wq_all_avg - h_wq_avg
    wq_h_diff = c_wq_h_avg - h_wq_avg

    report_text = "\n".join([
        f"Запусків: {NUM_RUNS:,}".replace(",", " "),
        "",
        f"Чесна черга ({HONEST_QUEUE_LEN} осіб):",
        f"  Час закінчення: {h_tot_avg:.2f} с",
        f"  Середнє очікування 1 людини: {h_wq_avg:.2f} с",
        "",
        f"Черга з чітером ({HONEST_QUEUE_LEN} + 1 на {CHEATER_POSITION + 1}-му місці):",
        f"  Час закінчення: {c_tot_avg:.2f} с",
        f"  Середнє очікування (усі {HONEST_QUEUE_LEN + 1}): {c_wq_all_avg:.2f} с",
        f"  Середнє очікування ({HONEST_QUEUE_LEN} чесних): {c_wq_h_avg:.2f} с",
        "",
        "Різниця:",
        f"  Час закінчення: {tot_diff:+.2f} с ({tot_diff / h_tot_avg:+.1%})",
        f"  Очікування (усі): {wq_all_diff:+.2f} с ({wq_all_diff / h_wq_avg:+.1%})",
        f"  Очікування (чесні): {wq_h_diff:+.2f} с ({wq_h_diff / h_wq_avg:+.1%})",
    ]) + "\n"

    base_dir = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    (base_dir / "results.txt").write_text(report_text, encoding="utf-8")
    print(report_text, end="")


if __name__ == "__main__":
    main()