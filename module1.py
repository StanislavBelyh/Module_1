import os

contacts = []

def load_contacts():
    global contacts
    contacts = []
    try:
        with open("contacts.txt", "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) == 3:
                    name, phone, email = parts
                    contacts.append({'name': name, 'phone': phone, 'email': email})
                else:
                    print(f"⚠️ Пропущена некорректная строка: {line.strip()}")
        print("✅ Контакты успешно загружены.")
    except FileNotFoundError:
        print("❌ Файл contacts.txt не найден. Будет создан новый файл.")
    return contacts

def save_contacts():
    with open("contacts.txt", "w", encoding="utf-8") as file:
        for contact in contacts:
            file.write(f"{contact['name']}, {contact['phone']}, {contact['email']}\n")
    print("✅ Контакты успешно сохранены.")

def add_contact():
    while True:
        print("\n----- Добавление нового контакта -----")
        name = input("Введите имя (или 'отмена' для выхода): ")
        if name.lower() == 'отмена':
            print("❌ Добавление контакта отменено.")
            return
        phone = input("Введите телефон (12 цифр): ")
        if phone.lower() == 'отмена':
            print("❌ Добавление контакта отменено.")
            return
        email = input("Введите email: ")
        if email.lower() == 'отмена':
            print("❌ Добавление контакта отменено.")
            return

        if not  name or not phone or not email:
            print("❌ Все поля должны быть заполнены. Попробуйте снова.")
            continue

        if '@' not in email or "." not in email:
            print("❌ Email должен содержать символы '@' и '.'. Попробуйте снова.")
            continue

        new_contact = {'name': name, 'phone': phone, 'email': email}
        contacts.append(new_contact)
        print(f"✅ Контакт '{name}' успешно добавлен!")
        save_contacts()
        break

def find_contacts():
    print("\n----- Поиск контактов -----")
    search_term = input("Введите имя или номер телефона для поиска: ")

    found_contacts = False

    for contact in contacts:
        if search_term.lower() in contact['name'].lower() or search_term == contact['phone']:
            print(f"Имя: {contact['name']}, Телефон: {contact['phone']}, Email: {contact['email']}")
            found_contacts = True

    if not found_contacts:
        print("❌ Контакт не найден.")

def delete_contact():
    print("\n----- Удаление контакта -----")
    search_term = input("Введите имя или номер телефона для удаления: ")

    found_contact = False

    for index, contact in enumerate(contacts):
        if search_term.lower() == contact['name'].lower() or search_term == contact['phone']:
            found_contact = True
            print(f"Контакт найден: Имя: {contact['name']}, Телефон: {contact['phone']}, Email: {contact['email']}")

            conformation = input("Вы уверены, что хотите удалить этот контакт? (да/нет): ").lower()

            if conformation == "да":
                del contacts[index]
                print("✅ Контакт удалён!")
                save_contacts()
            else:
                print("❌ Удаление отменено.")
            break

        if not found_contact:
            print("❌ Контакт не найден.")

def update_contact():
    print("\n----- Обновление контакта -----")
    search_term = input("Введите имя или номер телефона контакта, который хотите обновить: ")
    found_contact = False

    for contact in contacts:
        if search_term.lower() == contact['name'].lower() or search_term == contact['phone']:
            found_contact = True
            print(f"Контакт найден. Текущие данные: Имя: {contact['name']}, Телефон: {contact['phone']}, Email: {contact['email']}")

            new_name = input("Введите новое имя (оставьте пустым, чтобы не менять): ")
            new_phone = input("Введите новый телефон (12 цифр, оставьте пустым, чтобы не менять): ")
            new_email = input("Введите новый email (оставьте пустым, чтобы не менять): ")

            if new_name:
                contact['name'] = new_name
            if new_phone:
                if new_phone.isdigit() and len(new_phone) == 12:
                    contact['phone'] = new_phone
                else:
                    print("❌ Неверный формат телефона. Поле не обновлено.")

            if new_email:
                if '@' in new_email and '.' in new_email:
                    contact['email'] = new_email
                else:
                    print("❌ Неверный формат email. Поле не обновлено.")

            print("✅ Контакт успешно обновлён!")
            save_contacts()
            break

    if not found_contact:
        print("❌ Контакт не найден.")


def view_contacts():
    if not contacts:
        print("❌ Список контактов пуст.")
        return

    contacts.sort(key=lambda contact: contact['name'].lower())

    print("\n----- Список контактов (отсортирован по имени) -----")
    for contact in contacts:
        print(f"Имя: {contact['name']}, Телефон: {contact['phone']}, Email: {contact['email']}")
    print("--------------------------------------------------\n")


def main():
    global contacts
    contacts = load_contacts()

    while True:
        print("\n===== Меню =====\n")
        print("1. Добавить контакт")
        print("2. Найти контакт")
        print("3. Удалить контакт")
        print("4. Обновить контакт")
        print("5. Просмотреть контакты")
        print("6. Выйти")

        choice = input(("\nВыберите действие (1-6): "))

        if choice == '1':
            add_contact()
        elif choice == '2':
            find_contacts()
        elif choice == '3':
            delete_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            view_contacts()
        elif choice == '6':
            print("👋 Программа завершена. До свидания!")
            break
        else:
            print("❌ Неверный выбор. Пожалуйста, введите число от 1 до 6.")

if __name__ == "__main__":
    main()