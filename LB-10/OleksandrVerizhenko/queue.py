import random
import statistics
from dataclasses import dataclass

@dataclass
class SimulationConfig:
    queue_length: int = 20          # Фіксована довжина черги
    runs: int = 5000                # Кількість запусків (Монте-Карло)
    item_price: float = 100.0       # Вартість товару
    t_take_check: float = 2.0       # Взяти гроші та перевірити достатність (сек)
    t_hand_item: float = 3.0        # Видати товар (сек)
    t_change: float = 4.0           # Видача решти (сек), якщо спрацює 50/50
    t_cheater_extra: float = 1.0    # Невеликий час на фразу "та нехай вам залишиться"
    cheater_position: int = 5       # 0-based індекс чітера в черзі з чітером
    seed: int = 42
def simulate_queue(cfg: SimulationConfig, has_cheater: bool, rng: random.Random):
    total_times = []
    avg_waits = []
    for _ in range(cfg.runs):
        current_time = 0.0
        wait_times = []
        for i in range(cfg.queue_length):
            wait_times.append(current_time)

            is_cheater = has_cheater and (i == cfg.cheater_position)

            if is_cheater:
                paid_more = rng.random() < 0.7
                current_time += cfg.t_take_check
                current_time += cfg.t_hand_item
                if paid_more:
                    current_time += cfg.t_cheater_extra
                else:
                    if rng.random() < 0.5:
                        current_time += cfg.t_change
            else:
                current_time += cfg.t_take_check
                current_time += cfg.t_hand_item
                if rng.random() < 0.5:
                    current_time += cfg.t_change

        total_times.append(current_time)
        avg_waits.append(statistics.mean(wait_times))
    return {
        "finish_time_mean": statistics.mean(total_times),
        "finish_time_std": statistics.stdev(total_times) if cfg.runs > 1 else 0.0,
        "avg_wait_mean": statistics.mean(avg_waits),
        "avg_wait_std": statistics.stdev(avg_waits) if cfg.runs > 1 else 0.0,
    }
def format_report(cfg: SimulationConfig, honest: dict, cheater: dict) -> str:
    diff_finish = honest["finish_time_mean"] - cheater["finish_time_mean"]
    diff_wait = honest["avg_wait_mean"] - cheater["avg_wait_mean"]
    lines = [
        "LB-10: Результати оцінки ефективності обробки черги",
        "=" * 54,
        f"Довжина черги:          {cfg.queue_length}",
        f"Кількість запусків:      {cfg.runs}",
        f"Позиція чітера (0-idx):  {cfg.cheater_position}",
        f"Часи (сек): перевірка={cfg.t_take_check}, товар={cfg.t_hand_item}, решта={cfg.t_change}",
        "",
        "1. Чесна черга:",
        f"   Сер. час закінчення:  {honest['finish_time_mean']:.2f} с (±{honest['finish_time_std']:.2f})",
        f"   Сер. очікування 1 ос.: {honest['avg_wait_mean']:.2f} с (±{honest['avg_wait_std']:.2f})",
        "",
        "2. Черга з чітером:",
        f"   Сер. час закінчення:  {cheater['finish_time_mean']:.2f} с (±{cheater['finish_time_std']:.2f})",
        f"   Сер. очікування 1 ос.: {cheater['avg_wait_mean']:.2f} с (±{cheater['avg_wait_std']:.2f})",
        "",
        "Порівняння (чесна - з чітером):",
        f"   Різниця часу кінця:   {diff_finish:+.2f} с",
        f"   Різниця сер. очікув.: {diff_wait:+.2f} с",
    ]
    return "\n".join(lines) + "\n"
def main():
    cfg = SimulationConfig()
    rng_honest = random.Random(cfg.seed)
    rng_cheater = random.Random(cfg.seed + 1)
    honest_res = simulate_queue(cfg, has_cheater=False, rng=rng_honest)
    cheater_res = simulate_queue(cfg, has_cheater=True, rng=rng_cheater)
    report = format_report(cfg, honest_res, cheater_res)
    print(report)
    with open("results.txt", "w", encoding="utf-8") as f:
        f.write(report)

if __name__ == "__main__":
    main()