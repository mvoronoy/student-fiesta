import random
import statistics
import sys

N_CUSTOMERS = 10
CHEATER_POS = 2
RUNS = 100_000
SEED = 2026

PAY = (3.0, 6.0)
P_NOT_ENOUGH = 0.15
FIND_MORE = (5.0, 15.0)
GOODS = (3.0, 8.0)
P_CHANGE = 0.5
CHANGE = (4.0, 8.0)
CHEATER_PAY = (1.0, 2.0)

def u(interval):
    return random.uniform(*interval)

def honest_service():
    """Час обслуговування звичайного покупця."""
    t = u(PAY)
    if random.random() < P_NOT_ENOUGH:
        t += u(FIND_MORE)
    t += u(GOODS)
    if random.random() < P_CHANGE:
        t += u(CHANGE)
    return t

def cheater_service():
    """Час обслуговування чітера: решти не чекає ("та нехай вам залишиться")."""
    return u(CHEATER_PAY) + u(GOODS)

def run_queue(services):
    """Повертає (час закінчення черги, список часів очікування)."""
    clock, waits = 0.0, []
    for s in services:
        waits.append(clock)
        clock += s
    return clock, waits

def simulate():
    fair_end, fair_wait = [], []
    ch_end, ch_wait_all, ch_wait_honest, ch_wait_cheater = [], [], [], []
    ch_extra_after = []

    for _ in range(RUNS):
        honest = [honest_service() for _ in range(N_CUSTOMERS)]

        end, waits = run_queue(honest)
        fair_end.append(end)
        fair_wait.append(statistics.fmean(waits))

        services = honest[:CHEATER_POS] + [cheater_service()] + honest[CHEATER_POS:]
        end2, waits2 = run_queue(services)
        honest_waits2 = waits2[:CHEATER_POS] + waits2[CHEATER_POS + 1:]
        ch_end.append(end2)
        ch_wait_all.append(statistics.fmean(waits2))
        ch_wait_honest.append(statistics.fmean(honest_waits2))
        ch_wait_cheater.append(waits2[CHEATER_POS])
        ch_extra_after.append(statistics.fmean(
            w2 - w for w2, w in zip(honest_waits2[CHEATER_POS:], waits[CHEATER_POS:])))

    return {
        "fair_end": fair_end, "fair_wait": fair_wait,
        "ch_end": ch_end, "ch_wait_all": ch_wait_all,
        "ch_wait_honest": ch_wait_honest, "ch_wait_cheater": ch_wait_cheater,
        "ch_extra_after": ch_extra_after,
    }

def fmt(xs):
    m = statistics.fmean(xs)
    sd = statistics.stdev(xs)
    ci = 1.96 * sd / len(xs) ** 0.5
    return f"{m:8.2f} с  (± {ci:.2f} при 95%, σ = {sd:.2f}, min {min(xs):.1f}, max {max(xs):.1f})"

def report(r):
    lines = [
        "Параметри моделі:",
        f"  довжина черги N = {N_CUSTOMERS} покупців, кількість запусків = {RUNS}, seed = {SEED}",
        f"  чітер вклинюється після {CHEATER_POS}-го покупця",
        f"  оплата {PAY} с; грошей бракує з імовірністю {P_NOT_ENOUGH} -> пошук {FIND_MORE} с",
        f"  видача товару {GOODS} с; решта з імовірністю {P_CHANGE} -> {CHANGE} с",
        f"  чітер: оплата {CHEATER_PAY} с + видача товару, без решти",
        "",
        "1) Чесна черга",
        f"  Час закінчення черги:            {fmt(r['fair_end'])}",
        f"  Середній час очікування 1 особи: {fmt(r['fair_wait'])}",
        "",
        "2) Черга з чітером",
        f"  Час закінчення черги:            {fmt(r['ch_end'])}",
        f"  Середній час очікування 1 особи (усі {N_CUSTOMERS + 1}): {fmt(r['ch_wait_all'])}",
        f"  Середній час очікування чесного покупця: {fmt(r['ch_wait_honest'])}",
        f"  Очікування самого чітера:        {fmt(r['ch_wait_cheater'])}",
        f"  Додаткове очікування тих, хто за чітером: {fmt(r['ch_extra_after'])}",
        "",
        "Висновки:",
    ]
    fe, ce = statistics.fmean(r["fair_end"]), statistics.fmean(r["ch_end"])
    fw, cw = statistics.fmean(r["fair_wait"]), statistics.fmean(r["ch_wait_honest"])
    extra = statistics.fmean(r["ch_extra_after"])
    cheater_full = statistics.fmean(r["fair_end"])
    lines += [
        f"  * Через чітера черга закінчується на {ce - fe:.1f} с пізніше ({(ce / fe - 1) * 100:.1f}%).",
        f"  * Середнє очікування чесного покупця зростає з {fw:.1f} с до {cw:.1f} с "
        f"(+{(cw / fw - 1) * 100:.1f}%).",
        f"  * Кожен із {N_CUSTOMERS - CHEATER_POS} покупців за чітером чекає в середньому на {extra:.1f} с довше.",
        f"  * Чітер обслуговується швидше за звичайного покупця (немає перевірки грошей і решти),",
        f"    тому його вплив менший, ніж від ще одного звичайного покупця;",
        f"    сам він чекає ~{statistics.fmean(r['ch_wait_cheater']):.1f} с замість ~{cheater_full:.1f} с у кінці черги.",
    ]
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    random.seed(SEED)
    text = report(simulate())
    out = sys.argv[1] if len(sys.argv) > 1 else "results.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
