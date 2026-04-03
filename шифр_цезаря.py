def caesar_cipher(choice, choice1, choice2):
    if choice1 == 'русский':
        alphabet = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
    else:
        alphabet = 'abcdefghijklmnopqrstuvwxyz'

    shift = int(choice2)
    if choice == 'дешифрование':
        shift = -shift

    text = input('Введите текст: ')
    result = ''

    for i in text:
        if i.lower() in alphabet:
            index = alphabet.index(i.lower())
            new_index = (index + shift) % len(alphabet)

            if i.isupper():
                result += alphabet[new_index].upper()
            else:
                result += alphabet[new_index]
        else:
            result += i   # ← теперь правильно

    print('Результат:', result)


def main_menu():
    while True:
        choice = input('шифрование или дешифрование?: ').lower()
        if choice not in ['шифрование', 'дешифрование']:
            print('некорректный ввод')
            continue

        choice1 = input('алфавит (русский или английский): ').lower()
        if choice1 not in ['русский', 'английский']:
            print('некорректный ввод')
            continue

        choice2 = input('сдвиг: ')
        if not choice2.isdigit():
            print('некорректный ввод')
            continue

        caesar_cipher(choice, choice1, choice2)

        c = input('продолжить? (да/нет): ').lower()
        if c == 'нет':
            print('до свидания!')
            break


print('добро пожаловать в генератор шифра цезаря!')
main_menu()