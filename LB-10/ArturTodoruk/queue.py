import random

QUEUE_LEN = 7
RUNS = 100_000
CHEATER_POS = 1


def honest_time():
    t = random.uniform(3, 6)
    if random.random() < 0.1:
        t += random.uniform(3, 6)
    t += random.uniform(2, 4)
    if random.random() < 0.5:
        t += random.uniform(3, 7)
    return t


def cheater_time():
    t = random.uniform(2, 4)
    t += random.uniform(2, 4)
    if random.random() < 0.5:
        t += random.uniform(0.5, 1)
    return t


def simulate(with_cheater):
    clock, waits = 0.0, []
    for i in range(QUEUE_LEN):
        waits.append(clock)
        if with_cheater and i == CHEATER_POS:
            clock += cheater_time()
        else:
            clock += honest_time()
    return clock, sum(waits) / QUEUE_LEN


def run(with_cheater):
    ends, waits = zip(*(simulate(with_cheater) for _ in range(RUNS)))
    return sum(ends) / RUNS, sum(waits) / RUNS


def main():
    random.seed(1)
    fair_end, fair_wait = run(False)
    cheat_end, cheat_wait = run(True)

    text = (
        f"Довжина черги: {QUEUE_LEN}, запусків: {RUNS}\n\n"
        f"Чесна черга:\n"
        f"  час закінчення черги: {fair_end:.2f} с\n"
        f"  середнє очікування людини: {fair_wait:.2f} с\n\n"
        f"Черга з чітером (позиція {CHEATER_POS + 1}):\n"
        f"  час закінчення черги: {cheat_end:.2f} с\n"
        f"  середнє очікування людини: {cheat_wait:.2f} с\n\n"
        f"Різниця: закінчення {fair_end - cheat_end:.2f} с, "
        f"очікування {fair_wait - cheat_wait:.2f} с\n"
    )
    print(text)
    with open("results.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
