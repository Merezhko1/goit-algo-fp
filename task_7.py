import random
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ANALYTICAL = {
    2: 1 / 36,
    3: 2 / 36,
    4: 3 / 36,
    5: 4 / 36,
    6: 5 / 36,
    7: 6 / 36,
    8: 5 / 36,
    9: 4 / 36,
    10: 3 / 36,
    11: 2 / 36,
    12: 1 / 36,
}


def monte_carlo_dice(rolls=100000):
    counts = {total: 0 for total in range(2, 13)}

    for _ in range(rolls):
        first = random.randint(1, 6)
        second = random.randint(1, 6)
        counts[first + second] += 1

    probabilities = {total: counts[total] / rolls for total in counts}
    return counts, probabilities


def save_chart(probabilities, filename="outputs/task_7_dice_probabilities.png"):
    output_path = Path(filename)
    output_path.parent.mkdir(exist_ok=True)

    sums = list(probabilities.keys())
    values = [probabilities[total] * 100 for total in sums]

    plt.figure(figsize=(9, 5))
    plt.bar(sums, values, color="skyblue", edgecolor="black")
    plt.xlabel("Сума")
    plt.ylabel("Ймовірність, %")
    plt.title("Метод Монте-Карло для двох кубиків")
    plt.xticks(sums)
    plt.grid(axis="y", alpha=0.3)
    plt.savefig(output_path, dpi=150)
    plt.close()

    return output_path


if __name__ == "__main__":
    random.seed(42)
    rolls = 100000

    counts, probabilities = monte_carlo_dice(rolls)
    chart_path = save_chart(probabilities)

    print(f"Кількість кидків: {rolls}")
    print("Сума | Monte Carlo | Аналітично")

    for total in range(2, 13):
        monte_carlo = probabilities[total] * 100
        analytical = ANALYTICAL[total] * 100
        print(f"{total:>4} | {monte_carlo:>10.2f}% | {analytical:>9.2f}%")

    print(f"Графік збережено у файл: {chart_path}")

