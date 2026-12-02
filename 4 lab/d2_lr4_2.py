import random
numbers = [random.randint(1, 100) for _ in range(10)]
even_numbers = [n for n in numbers if n % 2 == 0]
greater_50 = [n for n in numbers if n > 50]

print(f"Исходный список: {numbers}")
print(f"Чётные числа: {even_numbers}")
print(f"Числа больше 50: {greater_50}")