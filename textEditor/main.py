def show_text(text):
    print("Текст:", text)

def add_text(text):
    new_part = input("Допишите текст: ")
    if text:
        text = text + " " + new_part
    else:
        text = new_part
    print("Итоговый текст:", text)
    return text

def clear_text():
    print("Текст очищен!")
    return ""


text = input("Введите текст: ")

while True:
    print("\n1 - Показать | 2 - Дописать | 3 - Очистить | 4 - Выход")
    choice = input("Действие: ")

    if choice == "1":
        show_text(text)
    elif choice == "2":
        text = add_text(text)
    elif choice == "3":
        text = clear_text()
    elif choice == "4":
        print("Завершение работы...")
        break
    else:
        print("Неверная команда!")
