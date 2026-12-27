import random

QUEUE_LENGTH = 10
RUNS = 10000


def honest_customer():
    time = random.uniform(5, 10)
    time += random.uniform(3, 6)
    if random.random() < 0.5:
        time += random.uniform(5, 15)
    return time


def cheater():
    time = random.uniform(3, 5)
    time += random.uniform(3, 6)
    return time


def serve(queue):
    clock = 0
    waits = []
    for customer in queue:
        waits.append(clock)
        clock += customer()
    return clock, sum(waits) / len(waits)


def fair_queue():
    return [honest_customer] * QUEUE_LENGTH


def queue_with_cheater():
    queue = [honest_customer] * QUEUE_LENGTH
    queue.insert(1, cheater)
    return queue


results = {}
for name, make_queue in (("Чесна черга", fair_queue), ("Черга з чітером", queue_with_cheater)):
    total_end = 0
    total_wait = 0
    for _ in range(RUNS):
        end, wait = serve(make_queue())
        total_end += end
        total_wait += wait
    results[name] = (total_end / RUNS, total_wait / RUNS)

with open("results.txt", "w", encoding="utf-8") as f:
    f.write(f"Довжина черги: {QUEUE_LENGTH}, запусків: {RUNS}\n\n")
    for name, (end, wait) in results.items():
        f.write(f"{name}:\n")
        f.write(f"  час закінчення черги: {end:.1f} c\n")
        f.write(f"  середній час очікування 1 людини: {wait:.1f} c\n\n")

print(open("results.txt", encoding="utf-8").read())