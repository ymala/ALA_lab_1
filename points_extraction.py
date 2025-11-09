import cv2
import numpy as np
import csv

# --- Налаштування ---
IMAGE_FILE = 'fish.png'
OUTPUT_CSV = 'fish_coordinates.csv'
TARGET_POINTS = 2000 # Бажана кількість точок (100-200)
# --------------------

print(f"Завантаження зображення: {IMAGE_FILE}...")

# 1. Завантажуємо зображення одразу в чорно-білому (grayscale) форматі
#    (Ваше зображення вже таке, але це гарна практика)
image = cv2.imread(IMAGE_FILE, cv2.IMREAD_GRAYSCALE)

if image is None:
    print(f"Помилка: не вдалося завантажити зображення {IMAGE_FILE}")
    exit()

# 2. Підготовка зображення (Бінаризація)
#    Нам потрібно, щоб лінії риби були БІЛИМИ (255), а фон ЧОРНИМ (0)
#    cv2.THRESH_BINARY_INV - робить інверсію (чорне -> біле, біле -> чорне)
_, binary_image = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY_INV)

# (Опціонально) Можете зберегти цей файл, щоб побачити, що відбувається
cv2.imwrite('fish_binary.png', binary_image)

print("Пошук контурів...")

# 3. Знаходимо контури
#    cv2.RETR_LIST - знаходить всі контури, не створюючи ієрархії (нам потрібні і тіло, і око)
#    cv2.CHAIN_APPROX_SIMPLE - економить пам'ять, зберігаючи лише ключові точки лінії
contours, _ = cv2.findContours(binary_image, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

if not contours:
    print("Помилка: не знайдено жодних контурів.")
    exit()

print(f"Знайдено {len(contours)} окремих контурів.")

# 4. Збираємо всі точки в один масив
all_points = np.vstack(contours)

# 5. Очищуємо формат (прибираємо зайвий вимір)
#    findContours повертає точки у форматі [[[x, y]]],
#    ми перетворюємо це на [[x, y]]
all_points = all_points.reshape(-1, 2)

total_found_points = len(all_points)
print(f"Всього знайдено {total_found_points} точок контуру.")

# 6. Просіюємо (семплуємо) точки, щоб отримати бажану кількість
#    Ми просто беремо кожну N-ту точку
step = max(1, total_found_points // TARGET_POINTS)
sampled_points = all_points[::step]

print(f"Після просіювання (кожна {step}-та точка) залишилось {len(sampled_points)} точок.")

# 7. Зберігаємо у CSV
with open(OUTPUT_CSV, 'w', newline='') as f:
    writer = csv.writer(f)
    # Записуємо заголовок
    writer.writerow(['x', 'y'])
    # Записуємо всі точки
    writer.writerows(sampled_points)

print(f"🎉 Успіх! Координати збережено у файл: {OUTPUT_CSV}")


# --- БОНУС: Візуалізація ---
# Давайте створимо зображення, щоб побачити, які точки ми вибрали

# Малюємо всі точки на білому фоні
visualization = np.full((image.shape[0], image.shape[1], 3), 255, dtype=np.uint8)

for (x, y) in sampled_points:
    # Малюємо маленьке червоне коло в кожній точці
    cv2.circle(visualization, (x, y), 1, (0, 0, 255), -1) # (B, G, R)

cv2.imwrite('fish_visualization.png', visualization)
print(f"Візуалізацію точок збережено у: fish_visualization.png")