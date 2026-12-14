from tasks import load_tasks, save_tasks
from tasks import add_task, list_tasks, edit_task, clear_tasks
from tasks import add_text, list_text, rewrite_word

tasks = load_tasks()
notebook = []

menu = input('Выберите где работать (блокнот / планировщик): ')

while True:
    if menu == 'планировщик':
        command = input('Введите команду (add / list / edit / clear / exit): ')
        if command == 'add':
            text = input('Текст задачи: ')
            add_task(tasks, text)
        elif command == 'list':
            list_tasks(tasks)
        elif command == 'edit':
            list_tasks(tasks)
            try:
                num = int(input('Номер задачи: '))
                new_text = input('Новый текст: ')
                edit_task(tasks, num, new_text)
            except ValueError:
                print('Введите число!')
        elif command == 'clear':
            clear_tasks(tasks)
        elif command == 'exit':
            save_tasks(tasks)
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
            nomer = 1
            for slovo in notebook:
                print(nomer, '-', slovo)
                nomer += 1
            try:
                num = int(input('Номер слова: '))
                new_text = input('Новое слово: ')
                rewrite_word(notebook, num, new_text)
            except ValueError:
                print('Введите число!')
        elif command_n == 'clear':
            notebook.clear()
            print('Текст очищен')
        elif command_n == 'exit':
            break
        else:
            print('Неизвестная команда')
    else:
        print('Неизвестный режим')
        break
