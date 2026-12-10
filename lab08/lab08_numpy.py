"""Практическое занятие 08. NumPy: массивы, форма, индексация и срезы.

Запуск: python lab08_numpy.py
"""

import numpy as np

# ===== Задание 1. Создание векторов и матриц =====
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("=== Задание 1 ===")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

# ===== Задание 2. Индексы и срезы в векторе =====
print("\n=== Задание 2 ===")
print("третий элемент:", hours[2])
print("последний элемент:", hours[-1])
print("элементы с индексами 2–5:", hours[2:6])
print("каждый второй элемент:", hours[::2])
print("в обратном порядке:", hours[::-1])

# ===== Задание 3. Строки и столбцы таблицы =====
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\n=== Задание 3 ===")
print("shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("вторая строка, третий столбец:", temperatures[1, 2])
print("первая строка:", temperatures[0])
print("последний столбец:", temperatures[:, -1])
print("первые две строки без первого столбца:\n", temperatures[:2, 1:])

central = temperatures[:2, 1:3]
print("центральный фрагмент 2x2:\n", central)
print("shape центрального фрагмента:", central.shape)

# ===== Задание 4. Прямоугольные срезы =====
matrix = np.arange(1, 26).reshape(5, 5)

print("\n=== Задание 4 ===")
first_three = matrix[:3]
print("первые три строки:\n", first_three)
print("shape:", first_three.shape)

last_two = matrix[-2:]
print("последние две строки:\n", last_two)
print("shape:", last_two.shape)

first_two_columns = matrix[:, :2]
print("первые два столбца:\n", first_two_columns)
print("shape:", first_two_columns.shape)

fragment = matrix[1:4, 2:5]
print("фрагмент (строки 1–3, столбцы 2–4):\n", fragment)
print("shape:", fragment.shape)

corner = matrix[-2:, -2:]
print("угловой блок 2x2:\n", corner)
print("shape:", corner.shape)
