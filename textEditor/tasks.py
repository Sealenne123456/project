def load_tasks():
    try:
        with open('tasks.txt', 'r', encoding='utf-8') as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open('tasks.txt', 'w', encoding='utf-8') as file:
        for task in tasks:
            file.write(task + '\n')

def add_task(tasks, text):
    tasks.append(text)

def list_tasks(tasks):
    nomer = 1
    for task in tasks:
        print(nomer, '-', task)
        nomer += 1

def edit_task(tasks, select_task, new_text):
    try:
        if select_task <= 0:
            print('Ошибка номера')
        else:
            tasks[select_task - 1] = new_text
    except IndexError:
        print('Такой задачи нет')

def clear_tasks(tasks):
    tasks.clear()
    print('Список очищен!')

def add_text(notebook, text_n):
    slova = text_n.split()
    notebook.extend(slova)

def list_text(notebook):
    print(' '.join(notebook))

def rewrite_word(notebook, select_word, new_text):
    try:
        if select_word <= 0:
            print('Ошибка номера')
        else:
            notebook[select_word - 1] = new_text
    except IndexError:
        print('Такого слова нет')
