n = int(input("Введите высоту пирамиды: "))

for i in range(1, n + 1):
    # Пробелы
    for _ in range(n - i):
        print(" ", end="")
    # Возрастание
    for j in range(1, i + 1):
        print(j, end="")
    # Убывание
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()