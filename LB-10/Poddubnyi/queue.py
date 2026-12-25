import random
import statistics

# Кількість покупців у черзі
QUEUE_LENGTH = 100

# Кількість запусків програми
RUNS = 10000

# Час виконання дій у секундах
PAYMENT_TIME = 2
CHECK_TIME = 1
PRODUCT_TIME = 3
CHANGE_TIME = 2
RESPONSE_TIME = 1


# Моделювання чесної черги
def fair_queue():
    current_time = 0
    waiting_times = []

    for i in range(QUEUE_LENGTH):
        # Час очікування покупця
        waiting_times.append(current_time)

        # Прийняти та перевірити гроші
        service_time = PAYMENT_TIME + CHECK_TIME

        # Видати товар
        service_time += PRODUCT_TIME

        # У 50% випадків видати решту
        if random.random() < 0.5:
            service_time += CHANGE_TIME

        current_time += service_time

    return current_time, statistics.mean(waiting_times)


# Моделювання черги з чітером
def cheater_queue():
    current_time = 0
    waiting_times = []

    for i in range(QUEUE_LENGTH):
        # Час очікування покупця
        waiting_times.append(current_time)

        # Чітер дає достатню суму грошей
        service_time = PAYMENT_TIME + CHECK_TIME

        # Видати товар
        service_time += PRODUCT_TIME

        # Якщо сума більша, чітер каже:
        # "Та нехай вам залишиться"
        if random.random() < 0.5:
            service_time += RESPONSE_TIME

        current_time += service_time

    return current_time, statistics.mean(waiting_times)


# Проведення експерименту
fair_results = []
cheater_results = []

for i in range(RUNS):
    fair_results.append(fair_queue())
    cheater_results.append(cheater_queue())


# Обчислення середніх результатів
fair_finish = statistics.mean(
    result[0] for result in fair_results
)

fair_wait = statistics.mean(
    result[1] for result in fair_results
)

cheater_finish = statistics.mean(
    result[0] for result in cheater_results
)

cheater_wait = statistics.mean(
    result[1] for result in cheater_results
)


# Формування текстового звіту
report = f"""

Оцінка ефективності обробки черги

Кількість покупців: {QUEUE_LENGTH}
Кількість запусків: {RUNS}

ЧЕСНА ЧЕРГА:
Середній час завершення черги: {fair_finish:.2f} секунд
Середній час очікування покупця: {fair_wait:.2f} секунд

ЧЕРГА З ЧІТЕРОМ:
Середній час завершення черги: {cheater_finish:.2f} секунд
Середній час очікування покупця: {cheater_wait:.2f} секунд

ПОРІВНЯННЯ:
Економія часу: {fair_finish - cheater_finish:.2f} секунд
"""

# Запис результатів у файл
with open("results.txt", "w", encoding="utf-8") as file:
    file.write(report)

print(report)
print("Результати збережено у файлі results.txt")