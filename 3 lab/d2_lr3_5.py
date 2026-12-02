products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

# Самый продаваемый
best_sold_name = None
best_sold = 0
for name, info in products.items():
    if info["sold"] > best_sold:
        best_sold = info["sold"]
        best_sold_name = name
print(f"Самый продаваемый товар: {best_sold_name}")

# Общая выручка и товар с максимальной выручкой
total_revenue = 0
best_revenue_name = None
best_revenue = 0

for name, info in products.items():
    revenue = info["price"] * info["sold"]
    total_revenue += revenue
    if revenue > best_revenue:
        best_revenue = revenue
        best_revenue_name = name

print(f"Общая выручка: {total_revenue}")
print(f"Товар с наибольшей выручкой: {best_revenue_name}")