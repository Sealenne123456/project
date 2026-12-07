from tasks import add_task, clear_tasks, list_tasks

tasks = []

while True:
    command = input('Введите команду (add / list / clear / exit): ')

    if command == 'add':
        text = input('Текст задачи: ')
        add_task(tasks, text)
    elif command == 'list':
        list_tasks(tasks)
    elif command == 'clear':
        clear_tasks(tasks)
    elif command == 'exit':
        break
    else:
        print('Неизвестная команда')
