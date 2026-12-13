from tasks import add_task, clear_tasks, list_tasks
from tasks import add_text, list_text, rewrite_word

tasks = []
notebook = []

menu = input('Выберите где работать: блокнот / планировщик: ')

while True:
    if menu == 'планировщик':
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

    elif menu == 'блокнот':
        command_n = input('Введите команду (add / list / edit / clear / exit): ')
        if command_n == 'add':
            text_n = input('Введите текст: ')
            add_text(notebook, text_n)
        elif command_n == 'list':
            list_text(notebook)
        elif command_n == 'edit':
            num = int(input('Номер слова: '))
            new_text = input('Новое слово: ')
            rewrite_word(notebook, num, new_text)
        elif command_n == 'clear':
            notebook.clear()
            print('Текст очищен')
        elif command_n == 'exit':
            break
