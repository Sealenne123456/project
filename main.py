tasks = []

print("Планировщик задач (v1)")
task = input("Введите новую задачу: ")
tasks.append(task)

print("Ваши задачи:")
for i, t in enumerate(tasks, 1):
    print(f"{i}. [ ] {t}")
