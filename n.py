def add_note():
    with open("note.txt", "a") as f:
        f.write(input("Добавь заметку: ") + "\n")
def view_note():
    with open("note.txt", "r") as f:
        y = f.read()
        print(y)
def del_note():
    try:
        with open("note.txt", "r") as f:
            notes = f.readlines()
    except FileNotFoundError:
        print("Заметок пока нет!")
        return
    if not notes:
        print("Заметок нет!")
        return
    print("Ваши заметки:")
    for index, note in enumerate(notes, 1):
        print(f"{index}. {note.strip()}")
    try:
        note_to_delete = int(input("Введите номер заметки для удаления: "))
    except ValueError:
        return
    if 1 <= note_to_delete <= len(notes):
        del notes[note_to_delete - 1]
        with open("note.txt", "w") as f:
            f.writelines(notes)
            print("Заметка удалена успешно!")
    else:
        print("Ошибка! Заметки с таким номером нет")

while True:
    print("1.Добавить заметку")
    print("2.Показать заметки")
    print("3.Удалить заметку")
    print("4.Выход")
    x = input("Выбери действие: ")
    if x == "1":
        add_note()
        continue
    elif x == "2":
        view_note()
        continue
    elif x == "3":
        del_note()
        continue
    elif x == "4":
        print("Хорошего дня!")
        break