def add_task(tasks, text):
    tasks.append(text)

def list_tasks(tasks):
    for task in tasks:
        print('-', task)

def clear_tasks(tasks):
    tasks.clear()
    print('Список очищен!')

def add_text(notebook, text_n):
    notebook.append(text_n)

def list_text(notebook):
    nomer = 1
    for text_sl in notebook:
        print(nomer, '-', text_sl)
        nomer += 1

def rewrite_word(notebook, select_word, new_text):
    notebook[select_word - 1] = new_text
