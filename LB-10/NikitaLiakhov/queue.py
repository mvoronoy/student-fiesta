import random

N = 7
RUNS = 100_000
CHEATER_POS = 1


def take_money():
    """Взяти гроші та перевірити, чи достатньо."""
    return random.uniform(3, 7)


def give_goods():
    """Видати товар."""
    return random.uniform(5, 15)


def give_change():
    """Видати решту."""
    return random.uniform(3, 8)


def honest_service():
    t = take_money() + give_goods()
    if random.random() < 0.5:
        t += give_change()
    return t


def cheater_service():

    return take_money() + give_goods()


def simulate(with_cheater):
    """Повертає."""
    services = [honest_service() for _ in range(N)]
    if with_cheater:
        services.insert(CHEATER_POS, cheater_service())

    clock = 0.0
    waits = []
    for s in services:
        waits.append(clock)   # в t=0
        clock += s
    return clock, waits


def run(with_cheater):
    total_finish = 0.0
    total_avg_wait = 0.0
    total_last_wait = 0.0
    for _ in range(RUNS):
        finish, waits = simulate(with_cheater)
        total_finish += finish
        total_avg_wait += sum(waits) / len(waits)
        total_last_wait += waits[-1]
    return (total_finish / RUNS,
            total_avg_wait / RUNS,
            total_last_wait / RUNS)


def main():
    random.seed(42)
    lines = [f"Запусків: {RUNS}, довжина черги: {N}", ""]
    for name, flag in (("Чесна черга", False), ("Черга з чітером", True)):
        finish, avg_wait, last_wait = run(flag)
        lines += [
            name,
            f"  Середній час закінчення черги: {finish:.2f} с",
            f"  Середній час очікування: {avg_wait:.2f} с",
            f"  Середнє очікування останнього в черзі: {last_wait:.2f} с",
            "",
        ]
    text = "\n".join(lines)
    print(text)
    with open("results.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()