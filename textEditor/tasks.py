def add_task(tasks, text):
    tasks.append(text)


def list_tasks(tasks):
    for task in tasks:
        print('-', task)


def clear_tasks(tasks):
    tasks.clear()
    print('Список очищен!')
