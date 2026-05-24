items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True,
    )

    selected_items = []
    total_cost = 0
    total_calories = 0

    for name, data in sorted_items:
        if total_cost + data["cost"] <= budget:
            selected_items.append(name)
            total_cost += data["cost"]
            total_calories += data["calories"]

    return selected_items, total_cost, total_calories


def dynamic_programming(items, budget):
    names = list(items.keys())
    table = [[0] * (budget + 1) for _ in range(len(names) + 1)]

    for i, name in enumerate(names, start=1):
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for current_budget in range(budget + 1):
            if cost <= current_budget:
                table[i][current_budget] = max(
                    table[i - 1][current_budget],
                    table[i - 1][current_budget - cost] + calories,
                )
            else:
                table[i][current_budget] = table[i - 1][current_budget]

    selected_items = []
    current_budget = budget

    for i in range(len(names), 0, -1):
        if table[i][current_budget] != table[i - 1][current_budget]:
            name = names[i - 1]
            selected_items.append(name)
            current_budget -= items[name]["cost"]

    selected_items.reverse()
    total_cost = sum(items[name]["cost"] for name in selected_items)
    total_calories = table[len(names)][budget]

    return selected_items, total_cost, total_calories


if __name__ == "__main__":
    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    dynamic_result = dynamic_programming(items, budget)

    print(f"Бюджет: {budget}")
    print("Жадібний алгоритм:", greedy_result)
    print("Динамічне програмування:", dynamic_result)

