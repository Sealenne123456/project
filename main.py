tasks = []

while True:
    print("\n1. Показать задачи")
    print("2. Добавить задачу")
    print("3. Отметить выполненной")
    print("4. Удалить задачу")
    print("5. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        if not tasks:
            print("Список пуст.")
        for i, task in enumerate(tasks, 1):
            mark = "x" if task["done"] else " "
            print(f"{i}. [{mark}] {task['title']}")
    elif choice == "2":
        title = input("Введите задачу: ").strip()
        if title == "":
            print("Ошибка: пустая задача.")
        else:
            tasks.append({"title": title, "done": False})
            print("Задача добавлена!")
    elif choice == "3":
        raw = input("Номер задачи: ")
        if raw.isdigit() and 1 <= int(raw) <= len(tasks):
            tasks[int(raw) - 1]["done"] = True
            print("Готово!")
        else:
            print("Неверный номер.")
    elif choice == "4":
        raw = input("Номер задачи: ")
        if raw.isdigit() and 1 <= int(raw) <= len(tasks):
            tasks.pop(int(raw) - 1)
            print("Удалено!")
        else:
            print("Неверный номер.")
    elif choice == "5":
        print("Выход.")
        break
    else:
        print("Введите число от 1 до 5.")
