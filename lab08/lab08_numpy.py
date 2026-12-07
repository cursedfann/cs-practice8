
import numpy as np


# Задание 1. Создание векторов и матриц

hours = np.arange(0, 24, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("Задание 1")
print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)

print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)


# Задание 2. Индексы и срезы вектора

print("\nЗадание 2")

print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2-5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])


# Задание 3. Строки и столбцы таблицы

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18]
])

print("\nЗадание 3")

print("Форма:", temperatures.shape)
print("Количество измерений:", temperatures.ndim)
print("Количество элементов:", temperatures.size)

print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:")
print(temperatures[:2, 1:])

central = temperatures[:2, 1:3]
print("Центральный фрагмент:")
print(central)
print("Форма центрального фрагмента:", central.shape)


# Задание 4. Прямоугольные срезы

matrix = np.arange(1, 26).reshape(5, 5)

print("\nЗадание 4")
print("Исходная матрица:")
print(matrix)

part = matrix[:3, :]
print("Первые три строки:")
print(part)
print("Форма:", part.shape)

part = matrix[-2:, :]
print("Последние две строки:")
print(part)
print("Форма:", part.shape)

part = matrix[:, :2]
print("Первые два столбца:")
print(part)
print("Форма:", part.shape)

part = matrix[1:4, 2:5]
print("Фрагмент строк 1-3 и столбцов 2-4:")
print(part)
print("Форма:", part.shape)

part = matrix[-2:, -2:]
print("Правый нижний угол 2x2:")
print(part)
print("Форма:", part.shape)


# Задание 5. Изменение массива с помощью срезов

print("\nЗадание 5")

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

print("Изменённый vector:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

print("Изменённая small_matrix:")
print(small_matrix)

changed_hours = hours.copy()
changed_hours[2:4] = 99
changed_hours[::2] = -1

print("Изменённый hours:", changed_hours)
print("Исходный hours:", hours)

# copy() нужен, чтобы изменения не затрагивали исходный массив.
# Без copy() changed_hours и hours ссылались бы на один массив.

changed_matrix = matrix.copy()

changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("Изменённая матрица:")
print(changed_matrix)
print("Исходная матрица:")
print(matrix)

# copy() создаёт независимую копию матрицы,
# поэтому исходная matrix остаётся неизменной.


# Задание 6. Изменение формы массива

print("\nЗадание 6")

numbers = np.arange(12)

table = numbers.reshape(3, 4)
transposed = table.T

print("numbers:", numbers)
print("Форма numbers:", numbers.shape)

print("table:")
print(table)
print("Форма table:", table.shape)

print("transposed:")
print(transposed)
print("Форма transposed:", transposed.shape)
