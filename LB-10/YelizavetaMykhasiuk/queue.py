from abc import ABC, abstractmethod
import random
import sys
sys.stdout.reconfigure(encoding="utf-8")

class Customer(ABC):
    reply = None

    @abstractmethod
    def serve(self, rng):
        pass

class AverageCustomer(Customer):
    def serve(self, rng):
        money = rng.uniform(5, 20)
        goods = rng.uniform(2, 10)
        change = 0
        if rng.random() < 0.5:
            change = rng.uniform(10, 15)
        return money + goods + change

class CheaterCustomer(Customer):
    reply = "та нехай вам залишиться"

    def serve(self, rng):
        money = rng.uniform(5, 20) * 0.5
        goods = rng.uniform(2, 10)
        return money + goods

class FixedSizeQueue:
    def __init__(self, customers):
        self.customers = customers

    def emulate(self, rng):
        current_time = 0
        total_wait = 0
        for customer in self.customers:
            total_wait += current_time
            current_time += customer.serve(rng)
        return current_time, total_wait / len(self.customers)

queue = 7
runs = 10_000
show = 1

rng = random.Random(42)

without_cheater = FixedSizeQueue([AverageCustomer() for _ in range(queue)])
with_cheater = FixedSizeQueue(
    [CheaterCustomer()] + [AverageCustomer() for _ in range(queue - 1)]
)

scenarios = {"Без чітера": without_cheater, "З чітером": with_cheater}

with open("results.txt", "w", encoding="utf-8") as f:
    for name, queue in scenarios.items():
        print(f"\n{name}")
        total_end = 0
        total_wait = 0

        for run in range(1, runs+1):
            end_time, avg_wait = queue.emulate(rng)
            total_end += end_time
            total_wait += avg_wait

            if run <= show:
                print(f"Запуск {run}: середнє очікування {avg_wait:.1f} с, "
                      f"черга закінчилась через {end_time:.1f} с")

        summary = (f"Підсумок за {runs} запусків:\n"
                   f"Середнє очікування: {total_wait / runs:.1f} с\n"
                   f"Середній час закінчення черги: {total_end / runs:.1f} с")
        print(summary)
        print(f"\n{name}\n{summary}", file=f)