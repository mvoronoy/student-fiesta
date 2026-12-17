import argparse
import random
from statistics import fmean
# Параметри моделі (усі часи - у секундах)
QUEUE_LENGTH = 7          # чесних людей у черзі (як на діаграмах)
RUNS = 100_000            # кількість запусків емуляції
SEED = 42                 # щоб результати можна було відтворити

TAKE_MONEY = (5, 15)      # взяти гроші у покупця
CHECK_MONEY = (1, 3)      # перевірити, чи достатньо
GIVE_GOODS = (10, 20)     # видати товар
GIVE_CHANGE = (5, 10)     # видати решту
P_CHANGE = 0.5            # 50/50 касир видає решту (для чесних покупців)
# Час обслуговування
def honest_service_time(rng: random.Random) -> float:
    """Чесний покупець: гроші -> перевірка -> товар -> (50/50) решта."""
    t = (rng.uniform(*TAKE_MONEY)
         + rng.uniform(*CHECK_MONEY)
         + rng.uniform(*GIVE_GOODS))
    if rng.random() < P_CHANGE:
        t += rng.uniform(*GIVE_CHANGE)
    return t


def cheater_service_time(rng: random.Random) -> float:
    """Чітер: дає точну суму, а якщо більше - каже "та нехай вам залишиться".
    Тому етапу видачі решти в нього ніколи немає."""
    return (rng.uniform(*TAKE_MONEY)
            + rng.uniform(*CHECK_MONEY)
            + rng.uniform(*GIVE_GOODS))
# Обробка черги одним касиром

def process_queue(service_times):
    """Усі стоять у черзі з моменту t=0, касир обслуговує по одному.
    Повертає (час закінчення черги, список часів очікування кожного)."""
    t = 0.0
    waits = []
    for s in service_times:
        waits.append(t)       # очікування = момент початку обслуговування
        t += s
    return t, waits


def process_with_cheater(honest_times, cheater_time, pos):
    """Чітер влазить у чергу на індекс pos (0 = першим, len = в кінець).
    Повертає (час закінчення, середнє очікування чесних, очікування чітера)."""
    times = honest_times[:pos] + [cheater_time] + honest_times[pos:]
    finish, waits = process_queue(times)
    honest_waits = waits[:pos] + waits[pos + 1:]
    return finish, fmean(honest_waits), waits[pos]
# Емуляція
def simulate(length: int, runs: int, seed: int) -> dict:
    rng = random.Random(seed)

    fair_finish, fair_wait = [], []
    cheat_finish, cheat_honest_wait, cheat_wait = [], [], []

    for _ in range(runs):
        # Ті самі чесні покупці використовуються в обох чергах,
        # тому різниця між чергами - це "чистий" ефект чітера.
        honest = [honest_service_time(rng) for _ in range(length)]
        cheater = cheater_service_time(rng)

        # 1) чесна черга
        finish, waits = process_queue(honest)
        fair_finish.append(finish)
        fair_wait.append(fmean(waits))

        # 2) черга з чітером (позиція випадкова)
        pos = rng.randint(0, length)
        f, hw, cw = process_with_cheater(honest, cheater, pos)
        cheat_finish.append(f)
        cheat_honest_wait.append(hw)
        cheat_wait.append(cw)

    return {
        "fair_finish": fmean(fair_finish),
        "fair_wait": fmean(fair_wait),
        "cheat_finish": fmean(cheat_finish),
        "cheat_honest_wait": fmean(cheat_honest_wait),
        "cheat_wait": fmean(cheat_wait),
    }
# Звіт
def build_report(length: int, runs: int, seed: int) -> str:
    r = simulate(length, runs, seed)
    return (
        f"Довжина черги: {length}, кількість запусків: {runs}\n"
        "\n"
        "Чесна черга\n"
        f"Час закінчення черги: {r['fair_finish']:.2f} с\n"
        f"Середнє очікування 1 людини: {r['fair_wait']:.2f} с\n"
        "\n"
        "Черга з чітером\n"
        f"Час закінчення черги: {r['cheat_finish']:.2f} с\n"
        f"Середнє очікування чесних: {r['cheat_honest_wait']:.2f} с\n"
        f"Середнє очікування чітера: {r['cheat_wait']:.2f} с\n"
        "\n"
        f"Різниця (час закінчення): {r['cheat_finish'] - r['fair_finish']:.2f} с\n"
    )


def main():
    parser = argparse.ArgumentParser(description="LB-10: емуляція черги")
    parser.add_argument("--length", type=int, default=QUEUE_LENGTH)
    parser.add_argument("--runs", type=int, default=RUNS)
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--output", default="results.txt")
    args = parser.parse_args()

    report = build_report(args.length, args.runs, args.seed)
    print(report)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Результат записано у {args.output}")


if __name__ == "__main__":
    main()