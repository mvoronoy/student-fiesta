import random

def honest():
    duration = random.uniform(3, 6)
    if random.random() < 0.1:
        duration += random.uniform(3, 6)
    duration += random.uniform(2, 4)
    if random.random() < 0.5:
        duration += random.uniform(3, 7)
    return duration

def cheater():
    duration = random.uniform(2, 4) + random.uniform(2, 4)
    if random.random() < 0.5:
        duration += random.uniform(0.5, 1)
    return duration

def emulate_once(queue_size, cheater_idx=None):
    current_time = 0.0
    wait_sum = 0.0
    for idx in range(queue_size):
        wait_sum += current_time
        if idx == cheater_idx:
            current_time += cheater()
        else:
            current_time += honest()
    return current_time, wait_sum / queue_size

def stats(runs, queue_size, cheater_idx=None):
    total_end = 0.0
    total_wait = 0.0
    for _ in range(runs):
        end_time, avg_wait = emulate_once(queue_size, cheater_idx)
        total_end += end_time
        total_wait += avg_wait
    return total_end / runs, total_wait / runs

def main():
    random.seed(42)
    queue_size = 7
    runs = 5000
    cheater_idx = 1
    std_end, std_wait = stats(runs, queue_size)
    mod_end, mod_wait = stats(runs, queue_size, cheater_idx)
    rep = (
        f"Розмір черги: {queue_size}\n"
        f" Кількість запусків: {runs}\n\n"
        f"Звичайна черга:\n"
        f"  Час завершення: {std_end:.2f} с\n"
        f"  Середнє очікування 1 людини: {std_wait:.2f} с\n\n"
        f"Черга з чітером позиція {cheater_idx + 1}:\n"
        f"  Час завершення: {mod_end:.2f} с\n"
        f"  Середнє очікування 1 людини: {mod_wait:.2f} с\n\n"
        f"Різниця: {std_end - mod_end:.2f} сек завершення, "
        f"{std_wait - mod_wait:.2f} сек очікування\n"
    )

    print(rep)
    with open("res.txt", "w", encoding="utf-8") as file:
        file.write(rep)

if __name__ == "__main__":
    main()