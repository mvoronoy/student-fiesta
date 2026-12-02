import random

QUEUE_LEN = 7
RUNS = 100_000
BANKNOTES = [20, 50, 100, 200]
CHEATER_POS = 1

T_TAKE_MONEY = 5
T_GIVE_GOODS = 10
T_GIVE_CHANGE = 8
JITTER = 0.3


def dur(base):
    return base * random.uniform(1 - JITTER, 1 + JITTER)


def make_customer():
    price = random.randrange(10, 200, 5)
    suitable = [b for b in BANKNOTES if b >= price]
    paid = random.choice(suitable) if suitable else price
    return price, paid


def simulate(with_cheater):
    t = 0.0
    waits = []
    for i in range(QUEUE_LEN):
        price, paid = make_customer()
        waits.append(t)

        is_cheater = with_cheater and i == CHEATER_POS
        if is_cheater:
            paid = price + random.choice([0, 5, 10])

        t += dur(T_TAKE_MONEY)
        if paid < price:
            continue
        t += dur(T_GIVE_GOODS)
        if is_cheater:
            continue
        if paid > price and random.random() < 0.5:
            t += dur(T_GIVE_CHANGE)
    return t, waits


def run(with_cheater):
    total_end = 0.0
    total_wait = 0.0
    for _ in range(RUNS):
        end, waits = simulate(with_cheater)
        total_end += end
        total_wait += sum(waits) / len(waits)
    return total_end / RUNS, total_wait / RUNS


def main():
    random.seed(42)
    fair_end, fair_wait = run(with_cheater=False)
    cheat_end, cheat_wait = run(with_cheater=True)

    lines = [
        "LB-10. Оцінка ефективності обробки черги",
        f"Довжина черги: {QUEUE_LEN}, кількість запусків: {RUNS}",
        "",
        "Чесна черга (7 звичайних покупців):",
        f"  Середній час закінчення черги:   {fair_end:.2f} с",
        f"  Середній час очікування людини:  {fair_wait:.2f} с",
        "",
        f"Черга з чітером (1 чітер на позиції {CHEATER_POS + 1}, 6 звичайних покупців):",
        f"  Середній час закінчення черги:   {cheat_end:.2f} с",
        f"  Середній час очікування людини:  {cheat_wait:.2f} с",
        "",
        f"Різниця за часом закінчення: {fair_end - cheat_end:.2f} с "
        f"({(fair_end - cheat_end) / fair_end * 100:.1f} %)",
        f"Різниця за часом очікування: {fair_wait - cheat_wait:.2f} с "
        f"({(fair_wait - cheat_wait) / fair_wait * 100:.1f} %)",
    ]
    text = "\n".join(lines)
    print(text)
    with open("results.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()