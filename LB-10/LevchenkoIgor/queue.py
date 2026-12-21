"""LB-10: симуляція чесної черги та черги з чітером."""
import random
from pathlib import Path

QUEUE_LENGTH = 7           # кількість людей у черзі (line1.png)
CHEATER_AFTER = 2          # чітер вклинюється після 2-ї людини (line2.png)
RUNS = 100_000             # кількість запусків
TAKE_MONEY = (5, 15)       # взяти гроші та перевірити, с
GIVE_GOODS = (10, 20)      # видати товар, с
GIVE_CHANGE = (5, 20)      # видати решту, с
CHEATER_PHRASE = 2         # "та нехай вам залишиться", с
CHANGE_PROBABILITY = 0.5


def serve(is_cheater):
    """Час обслуговування однієї людини."""
    time = random.uniform(*TAKE_MONEY) + random.uniform(*GIVE_GOODS)
    if random.random() < CHANGE_PROBABILITY:
        time += CHEATER_PHRASE if is_cheater else random.uniform(*GIVE_CHANGE)
    return time


def simulate(with_cheater):
    """Повертає (час закінчення черги, середнє очікування чесного покупця)."""
    clock = total_wait = 0.0
    for position in range(QUEUE_LENGTH):
        if with_cheater and position == CHEATER_AFTER:
            clock += serve(True)     # зайвий покупець поза чергою
        total_wait += clock          # скільки людина чекала до своєї черги
        clock += serve(False)
    return clock, total_wait / QUEUE_LENGTH


def average(with_cheater):
    results = [simulate(with_cheater) for _ in range(RUNS)]
    return tuple(sum(column) / RUNS for column in zip(*results))


def main():
    random.seed(42)          # щоб результат можна було повторити
    honest = average(False)
    cheat = average(True)

    report = (
        f"Людей у черзі: {QUEUE_LENGTH}, запусків: {RUNS}\n\n"
        f"Чесна черга:\n"
        f"  час закінчення черги: {honest[0]:.1f} с\n"
        f"  середнє очікування однієї людини: {honest[1]:.1f} с\n\n"
        f"Черга з чітером (вклинюється після {CHEATER_AFTER}-ї людини):\n"
        f"  час закінчення черги: {cheat[0]:.1f} с\n"
        f"  середнє очікування однієї людини: {cheat[1]:.1f} с\n\n"
        f"Затримка через чітера:\n"
        f"  час закінчення черги: {cheat[0] - honest[0]:.1f} с\n"
        f"  середнє очікування: {cheat[1] - honest[1]:.1f} с\n"
    )
    print(report)
    Path(__file__).with_name("results.txt").write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()