import random

QUEUE_LEN = 7
CHEATER_POS = 1
RUNS = 100_000

T_TAKE_MONEY = (5, 10)
T_CHECK = (1, 3)
T_GIVE_GOODS = (10, 30)
T_GIVE_CHANGE = (5, 15)
P_CHANGE = 0.5


def rnd(rng):
    return random.uniform(*rng)


def service_time(is_cheater):
    """Час обслуговування однієї людини."""
    t = rnd(T_TAKE_MONEY) + rnd(T_CHECK) + rnd(T_GIVE_GOODS)
    if not is_cheater and random.random() < P_CHANGE:
        t += rnd(T_GIVE_CHANGE)
    return t


def simulate(with_cheater):
    """Повертає"""
    clock = 0.0
    waits = []
    for i in range(QUEUE_LEN):
        waits.append(clock)
        is_cheater = with_cheater and i == CHEATER_POS
        clock += service_time(is_cheater)
    return clock, waits


def run(with_cheater):
    total_end = 0.0
    total_wait_first = 0.0   # очікування 1-єї людини (до початку обслуговування)
    total_finish_first = 0.0 # час, коли 1-ша людина пішла
    total_wait_avg = 0.0     # середнє очікування по всій черзі

    for _ in range(RUNS):
        end, waits = simulate(with_cheater)
        total_end += end
        total_wait_first += waits[0]
        total_finish_first += waits[1]  # початок обслуговування 2-ї = кінець 1-ї
        total_wait_avg += sum(waits) / len(waits)

    return (total_end / RUNS,
            total_wait_first / RUNS,
            total_finish_first / RUNS,
            total_wait_avg / RUNS)


def main():
    honest = run(False)
    cheat = run(True)

    lines = [
        f"Довжина черги: {QUEUE_LEN}, кількість запусків: {RUNS}",
        "",
        " Чесна черга ",
        f"Середній час закінчення черги: {honest[0]:.2f} с",
        f"Очікування 1-єї людини до обслуговування: {honest[1]:.2f} с",
        f"Час, коли 1-ша людина завершила: {honest[2]:.2f} с",
        f"Середнє очікування по черзі: {honest[3]:.2f} с",
        "",
        "Черга з чітером ",
        f"Середній час закінчення черги: {cheat[0]:.2f} с",
        f"Очікування 1-єї людини до обслуговування: {cheat[1]:.2f} с",
        f"Час, коли 1-ша людина завершила: {cheat[2]:.2f} с",
        f"Середнє очікування по черзі: {cheat[3]:.2f} с",
        "",
        f"Різниця (час закінчення): {honest[0] - cheat[0]:.2f} с",
    ]
    text = "\n".join(lines)
    print(text)
    with open("results.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()