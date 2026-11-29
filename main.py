tasks = []

while True:
    print("\n1. Показать задачи")
    print("2. Добавить задачу")
    print("3. Отметить выполненной")
    print("4. Удалить задачу")
    print("5. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        for i, task in enumerate(tasks, 1):
            mark = "x" if task["done"] else " "
            print(f"{i}. [{mark}] {task['title']}")
    elif choice == "2":
        title = input("Введите задачу: ")
        tasks.append({"title": title, "done": False})
        print("Задача добавлена!")
    elif choice == "3":
        num = int(input("Номер задачи: ")) - 1
        tasks[num]["done"] = True
        print("Готово!")
    elif choice == "4":
        num = int(input("Номер задачи: ")) - 1
        tasks.pop(num)
        print("Удалено!")
    elif choice == "5":
        break
