"""Практическое занятие 10. NumPy: матрицы, тензоры и np.linalg."""

import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Создаёт таблицу формы (rows, columns) из чисел от 0 по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]:
    """Возвращает прямоугольный фрагмент матрицы обычным срезом."""
    arr = np.asarray(matrix, dtype=float)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    """В независимой копии заменяет прямоугольный срез одним значением."""
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(
    matrix: list[list[float]],
    vector: list[float],
) -> list[float]:
    """Умножает матрицу на вектор через оператор @."""
    left = np.asarray(matrix, dtype=float)
    right = np.asarray(vector, dtype=float)
    return (left @ right).tolist()
