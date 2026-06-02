import time
import random

people = {}
cards = {}
letters = {}

# регистрация
def register():
    print("\n===РЕГИСТРАЦИЯ ===")
    username = input("введите имя пользователя: ")

    if username in people:
        print("Недоступное имя пользователя!")
        return None

    password = input("пароль(минимальное кол-во 5 символов,только латинские буквы и цифры):")

    if len(password) < 5 or not password.isalnum():
        print("Неверный пароль!")
        return None

    people[username] = password
    cards[username] = []
    letters[username] = []

    print("Регистрация прошла успешно!")
    return username

# вход
def login():
    print("\n=== Вход ====")
    username = input("Имя пользователя :")
    password = input("Пароль :")

    if people.get(username) == password:
        print("Вход выполнен!")
        return None
    else:
        print("Неверные данные!")
        return None

# карты
def add_card(user):
    question = input("Введите вопрос: ")
    answer = input("Введите ответ : ")

    card = {
        "question": question,
        "answer": answer
    }

    if user not in cards:
        cards[user] = []
    cards[user].append(card)
    print('Карточка добавлена')

    cards[user].append(cards)
    print("Карточек добавлена")

def review_card(user):
    if not cards[user]:
        print("Карточек пока нет")
        return

    card = random.choice(cards[user])

    print("\nВопрос:")
    print(card['question'])

    input("Нажмите Enter чтобы увидеть ответ.....")

    print("Ответ:")
    print(card["answer"])

# викторина
def quiz(user):
    if not cards[user]:
        print("Нет карточек для викторины.")
        return

    score = 0
    shuffled_cards = random.sample(cards[user], len(cards[user]))

    for card in shuffled_cards:
        print("\nВопрос: ")
        print(card["question"])

        start_time = time.time()
        user_answer = input("Ваш ответ (30 секунд) :")
        end_time = time.time()

        if end_time - start_time > 30:
            print("Время вышло!")
            continue

        if user_answer.lower() == card["answer"].lower():
            print("Правильно!")
            score += 1
        else:
            print("Неправильно.")
            print("Правильный ответ:", card["answer"])

        print("\nВикторина завершена.")
        print("Правильных ответов:", score, "/", len(cards[user]))

def add_letter(user):
    letter = input("Введите текст: ")
    letters[user].append(letter)
    print("Запись сохранена.")

def view_letters(user):
    if not letters[user]:
        print("Записей нет.")
        return

    print("\nВаши записи:")
    for i, letter in enumerate(letters[user], 1):
        print(str(i) + ". " + letter)

def delete_letter(user):
    view_letters(user)

    if not letters[user]:
        return

    try:
        number = int(input("Введите номер для удаления: "))
        if 1 <= number <= len(letters[user]):
            letters[user].pop(number - 1)
            print("Удалено.")
        else:
            print("Неверный номер.")
    except:
        print("Ошибка ввода.")

# меню
def main():
    print("=== добро пожаловать ===")

    current_user = None

    while not current_user:
        print("\n1. Вход")
        print("2. Регистрация")
        choice = input("Выбор: ")

        if choice == "1":
            current_user = login()
        elif choice == "2":
            current_user = register()
        else:
            print("Неверный выбор.")

        while True:
            print("\n=== Главное меню ===")
            print("1. Добавить карточку")
            print("2. Повторить карточку")
            print("3. Викторина")
            print("4. Добавить запись")
            print("5. Посмотреть записи")
            print("6. Удалить запись")
            print("7. Выйти")

            choice = input("Выбор: ")

            if choice == "1":
                add_card(current_user)
            elif choice == "2":
                review_card(current_user)
            elif choice == "3":
                quiz(current_user)
            elif choice == "4":
                add_letter(current_user)
            elif choice == "5":
                view_letters(current_user)
            elif choice == "6":
                delete_letter(current_user)
            elif choice == "7":
                print("Выход из программы...")
                break
            else:
                print("Неверный выбор.")

if __name__ == "__main__":
    main()





