count = int(input("Сколько чисел вы хотите ввести? "))
numbers = []

for i in range(count):
    num = float(input(f"Введите число {i + 1}: "))
    numbers.append(num)

maximum = max(numbers)
minimum = min(numbers)
average = sum(numbers) / len(numbers)

above_avg = 0
for num in numbers:
    if num > average:
        above_avg += 1

print("Результаты:")
print(f"Максимальное: {maximum:g}")
print(f"Минимальное: {minimum:g}")
print(f"Среднее: {average}")
print(f"Чисел больше среднего: {above_avg}")