fruits = {
    "яблоко": 5,
    "банан": 3,
    "апельсин": 10,
    "арбуз": 33
}

print("Начальное состояние:")
for fruit, count in fruits.items():
    print(f"За прилавком есть {count} {fruit}")

fruits["яблоко"] -= 2

# Диасик украл все арбузы
fruits["арбуз"] = 0

print("\nИтоговое состояние:")
for fruit, count in fruits.items():
    print(f"За прилавком осталось {count} {fruit}")