import random

def get_numbers_ticket(min, max, quantity):
    """
    Параметри:
        min (int): Мінімальне число (>= 1)
        max (int): Максимальне число (<= 1000)
        quantity (int): Кількість чисел для вибору
    """

    # Валідація даних.
    # Повертаємо порожній список, якщо дані некоректні
    if not (1 <= min <= max <= 1000):
        return []
    if quantity < 1 or quantity > (max - min + 1):
        return []

    # Генеруємо унікальні числа в заданому діапазоні
    result = random.sample(range(min, max + 1), quantity)

    # Сортуємо числа в списку за зростанням
    return sorted(result)

# Тестування функції з неправильними даними
print(get_numbers_ticket(-1, 1200, 10))
print(get_numbers_ticket(-10, 10, 5))
print(get_numbers_ticket(1000, 1200, 10))
print(get_numbers_ticket(10, 4, 5))
print(get_numbers_ticket(10, 14, 6))

# Тестування функції з правильними даними
print(get_numbers_ticket(1, 49, 6))
