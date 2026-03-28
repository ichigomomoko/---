import random

def is_valid(num):
    return str(num).isdigit() and 1 <= int(num) <= 100

def main(num):
    print('Добро пожаловать в числовую угадайку')
    r = random.randint(1, 100)
    a = input('Введите число от 1 до 100: ')
    c = 0
    while True:
        a = input('Введите число от 1 до 100: ')
        
        if not is_valid(a):
            print('Некорректный ввод. Пожалуйста, введите число от 1 до 100.')
            continue

        a = int(a)
        c += 1

        if a == r:
            print('Вы угадали!')
            print(f'Вы угадали с {c} попытки.')
            print('Спасибо, что играли в числовую угадайку. Еще увидимся...')
            break
        elif a < r:
            print('Загаданное число больше.')
        else:
            print('Загаданное число меньше.')


main(0)
