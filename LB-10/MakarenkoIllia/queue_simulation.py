import random
from pathlib import Path

QUEUE_LENGTH = 7
RUNS = 100_000
SEED = 42
PAYMENT_TIME = (2.0, 4.0)
PRODUCT_TIME = (3.0, 6.0)
CHANGE_TIME = (2.0, 5.0)
REPLY_TIME = (0.5, 1.5)
CHANGE_PROBABILITY = 0.5


def serve_queue(service_times):
    """Повертає час завершення черги та середній час очікування."""
    elapsed = 0.0
    total_wait = 0.0
    for service_time in service_times:
        total_wait += elapsed
        elapsed += service_time
    return elapsed, total_wait / len(service_times)


def simulate():
    if QUEUE_LENGTH < 1 or RUNS < 1:
        raise ValueError('QUEUE_LENGTH та RUNS мають бути додатними.')
    rng = random.Random(SEED)
    fair_total = fair_wait = cheat_total = cheat_wait = 0.0
    for _ in range(RUNS):
        cheater = rng.randrange(QUEUE_LENGTH)
        fair_times = []
        cheat_times = []
        for i in range(QUEUE_LENGTH):
            payment = rng.uniform(*PAYMENT_TIME)
            product = rng.uniform(*PRODUCT_TIME)
            needs_change = rng.random() < CHANGE_PROBABILITY
            change = rng.uniform(*CHANGE_TIME) if needs_change else 0.0
            fair_time = payment + product + change
            fair_times.append(fair_time)
            if i == cheater and needs_change:
                reply = rng.uniform(*REPLY_TIME)
                cheat_times.append(payment + product + reply)
            else:
                cheat_times.append(fair_time)
        total, wait = serve_queue(fair_times)
        fair_total += total
        fair_wait += wait
        total, wait = serve_queue(cheat_times)
        cheat_total += total
        cheat_wait += wait
    return tuple(value / RUNS for value in
                 (fair_total, fair_wait, cheat_total, cheat_wait))


def reduction(before, after):
    return (before - after) / before * 100 if before else 0.0


def main():
    ft, fw, ct, cw = simulate()
    report = f'''ІМІТАЦІЙНЕ МОДЕЛЮВАННЯ ЧЕРГИ ДО КАСИ

ПАРАМЕТРИ
Довжина кожної черги: {QUEUE_LENGTH} осіб
Кількість парних запусків: {RUNS:,}
Початкове значення генератора випадкових чисел: {SEED}
Кількість касирів: 1
Кількість чітерів у другій черзі: 1 (випадкова позиція)
Прийняття та перевірка грошей: {PAYMENT_TIME[0]}–{PAYMENT_TIME[1]} с
Видача товару: {PRODUCT_TIME[0]}–{PRODUCT_TIME[1]} с
Видача решти: {CHANGE_TIME[0]}–{CHANGE_TIME[1]} с
Відмова від решти (репліка чітера): {REPLY_TIME[0]}–{REPLY_TIME[1]} с
Імовірність потреби в решті: {CHANGE_PROBABILITY:.0%}

ПРИПУЩЕННЯ
Усі покупці перебувають у черзі з моменту t = 0.
Нові покупці не приходять. Касир обслуговує послідовно.
Усім покупцям вистачає грошей, а касир завжди перевіряє суму.
З імовірністю 50% покупець платить точно, інакше — більше.
Чітер у разі переплати відмовляється від решти; решту не видають.
Чітер замінює одного покупця, не змінюючи довжину та порядок черги.
Час кожної дії має рівномірний розподіл у заданих межах.
Обидві черги в межах запуску мають однакові базові часи дій та ознаки переплати.
Очікування — час від t = 0 до початку власного обслуговування.

РЕЗУЛЬТАТИ (середні за всіма запусками)
Показник                              Чесна черга    З чітером
Час завершення черги, с                {ft:10.4f}    {ct:10.4f}
Середній час очікування 1 особи, с     {fw:10.4f}    {cw:10.4f}

ЗМІНА
Скорочення часу завершення: {ft-ct:.4f} с ({reduction(ft, ct):.2f}%)
Скорочення середнього очікування: {fw-cw:.4f} с ({reduction(fw, cw):.2f}%)

ВИСНОВОК
За прийнятих параметрів відмова від решти скорочує загальний
час обслуговування та середній час очікування покупців.
Результати є оцінкою моделі, а не вимірами роботи реальної каси.
'''
    output = Path(__file__).with_name('queue_results.txt')
    output.write_text(report, encoding='utf-8-sig')
    print(report)


if __name__ == '__main__':
    main()
