tasks = []

while True:
    print("\n1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную")
    print("4 - Выйти")
    choice = input("Выберите действие: ")

    if choice == "1":
        if not tasks:
            print("Задач нет")
        else:
            print("Ваши задачи:")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

    elif choice == "2":
        task = input("Введите задачу: ")
        tasks.append(task)
        print("Задача добавлена")

    elif choice == "3":
        if not tasks:
            print("Задач нет")
            continue
        print("Ваши задачи:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
        num = int(input("Какую задачу выполнили? ")) - 1
        if 0 <= num < len(tasks):
            removed = tasks.pop(num)
            print(f'Задача "{removed}" удалена!')
        else:
            print("Неверный номер")

    elif choice == "4":
        break