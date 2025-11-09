import math

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def draw_points_2d(*args: np.ndarray) -> None:
    num_plots = len(args)
    if num_plots == 1:
        cols = 1
        rows = 1
    else:
        rows = 2
        cols = int(math.ceil(num_plots / rows))

    base_size = 3
    fig, axes = plt.subplots(rows, cols,
                             figsize=(cols * base_size, rows * base_size),
                             squeeze=False)
    axes_flat = axes.flatten()

    for i, X in enumerate(args):

        ax = axes_flat[i]

        x_coords = X[:, 0]
        y_coords = X[:, 1]

        ax.scatter(x_coords, y_coords, s=1, c='red')
        ax.invert_yaxis()
        ax.set_aspect('equal')
        ax.axis('off')

    for i in range(num_plots, len(axes_flat)):
        axes_flat[i].axis('off')

    plt.tight_layout()
    plt.show()


def draw_points_3d(objects: list[tuple]) -> None:
    num_objects = len(objects)
    if num_objects == 0:
        print("Немає об'єктів для відображення.")
        return

    # Створюємо сітку (grid) 1xN для графіків
    # figsize робимо широким, щоб умістити всі графіки в рядку
    fig, axes = plt.subplots(1, num_objects,
                             figsize=(4 * num_objects, 4),
                             subplot_kw={'projection': '3d'})

    # Якщо об'єкт один, subplots повертає не масив, а один ax.
    # Треба "обернути" його в список, щоб zip та ітерація спрацювали.
    if num_objects == 1:
        axes = [axes]

    # Малюємо кожен об'єкт у своєму subplot (ax)
    for ax, (vertices, faces) in zip(axes, objects):

        # --- Логіка з вашої оригінальної функції ---

        # Перевіряємо, що vertices мають правильну форму (N, 3)
        if vertices.shape[1] != 3:
            print(f"Помилка: об'єкт має неправильну форму {vertices.shape}. Очікується (N, 3).")
            # Можливо, об'єкт транспонований? Спробуємо виправити.
            if vertices.shape[0] == 3:
                vertices = vertices.T
            else:
                continue  # Пропускаємо цей об'єкт

        mesh = Poly3DCollection([vertices[face] for face in faces],
                                alpha=0.3, edgecolor='k')
        ax.add_collection3d(mesh)

        ax.scatter(vertices[:, 0], vertices[:, 1], vertices[:, 2], s=2, c='r')

        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")

        ax.auto_scale_xyz(vertices[:, 0], vertices[:, 1], vertices[:, 2])
        # --- Кінець оригінальної логіки ---

    plt.tight_layout()  # Автоматично налаштовує відступи
    plt.show()