# Пользователь вводит 3 числа, сказать сколько из них положительных
# и сколько отрицательных

num_1 = float(input('Введите число 1: '))
num_2 = float(input('Введите число 2: '))
num_3 = float(input('Введите число 3: '))

positive = (num_1 > 0) + (num_2 > 0) + (num_3 > 0)
negative = (num_1 < 0) + (num_2 < 0) + (num_3 < 0)
info = f'Положительных: {positive}, отрицательных: {negative}'
print(info)