import argparse
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def draw_pythagoras_tree(ax, x, y, length, angle, level):
    if level == 0:
        return

    x2 = x + length * math.cos(angle)
    y2 = y + length * math.sin(angle)

    ax.plot([x, x2], [y, y2], color="brown", linewidth=max(level / 2, 0.7))

    new_length = length * 0.72
    draw_pythagoras_tree(ax, x2, y2, new_length, angle + math.pi / 4, level - 1)
    draw_pythagoras_tree(ax, x2, y2, new_length, angle - math.pi / 4, level - 1)


def save_tree(level, filename="outputs/task_2_pythagoras_tree.png"):
    output_path = Path(filename)
    output_path.parent.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 8))
    draw_pythagoras_tree(ax, 0, 0, 1.5, math.pi / 2, level)
    ax.set_aspect("equal")
    ax.axis("off")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close(fig)

    return output_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("level", nargs="?", type=int, default=8)
    args = parser.parse_args()

    path = save_tree(args.level)
    print(f"Дерево Піфагора збережено у файл: {path}")

