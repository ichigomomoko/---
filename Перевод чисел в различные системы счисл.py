#Перевод чисел в различные системы счисления

print('Добро пожаловать в переводчик чисел в различные системы счисления!')

def to_base(value, base):
    if value == 0:
        return '0'
    digits = '0123456789ABCDEF'
    result = ''
    while value > 0:
        result = digits[value % base] + result
        value //= base
    return result

def is_valid_number(n, base):
    n = n.strip().upper()
    if n.startswith('-'):
        n = n[1:]
    if n == '':
        return False
    digits = '0123456789ABCDEF'[:base]
    return all(ch in digits for ch in n)

def binary_convert(n, c2):
    try:       
        return to_base(int(n, 2), int(c2))
    except ValueError:
        return None
    
def ternary_convert(n, c2):
    try:
        return to_base(int(n, 3), int(c2))
    except ValueError:
        return None
    
def octal_convert(n, c2):
    try:
        return to_base(int(n, 8), int(c2))
    except ValueError:
        return None

def decimal_convert(n, c2):
    try:
        return to_base(int(n, 10), int(c2))
    except ValueError:
        return None
    
def hexadecimal_convert(n, c2):
    try:
        return to_base(int(n, 16), int(c2))
    except ValueError:
        return None

def other_convert(n, a, b):  
    try:
        return to_base(int(n, a), b)
    except ValueError:
        return None 

def main():
    while True:
        print('Выберите систему счисления из какой хотите перевести число:')
        print('2. Двоичная')
        print('3. Троичная')
        print('8. Восьмеричная')
        print('10. Десятичная')
        print('16. Шестнадцатеричная')
        print('0. Другая')
        c1 = input('Введите номер системы счисления: ')
        if c1 not in ['2', '3', '8', '10', '16', '0']:
            print('Ошибка! Неверный номер системы счисления.')
            continue
        print('Теперь выберите систему счисления в которую хотите перевести число:')
        print('2. Двоичная')
        print('3. Троичная')
        print('8. Восьмеричная')
        print('10. Десятичная')
        print('16. Шестнадцатеричная')
        print('0. Другая')
        c2 = input('Введите номер системы счисления: ')
        if c2 not in ['2', '3', '8', '10', '16', '0']:
            print('Ошибка! Неверный номер системы счисления.')
            continue
        if c2 == '0':
            try:
                c2 = int(input('Введите систему счисления в которую хотите перевести число: '))
            except ValueError:
                print('Ошибка! Неверный номер системы счисления.')
                continue
        else:
            c2 = int(c2)
        n = input('Введите число для перевода: ')
        if c1 != '0' and not is_valid_number(n, int(c1)):
            print('Ошибка! Введено не число для выбранной системы счисления.')
            continue
        result = None
        
        if c1 == '2':
            result = binary_convert(n, c2)
        elif c1 == '3':
            result = ternary_convert(n, c2)
        elif c1 == '8':
            result = octal_convert(n, c2)
        elif c1 == '10':
            result = decimal_convert(n, c2)
        elif c1 == '16':
            result = hexadecimal_convert(n, c2)
        elif c1 == '0':
            try:
                a = int(input('Введите систему счисления из какой хотите перевести число: '))
                b = int(input('Введите систему счисления в которую хотите перевести число: '))
            except ValueError:
                print('Ошибка! Неверный номер системы счисления.')
                continue
            if not is_valid_number(n, a):
                print('Ошибка! Введено не число для выбранной системы счисления.')
                continue
            result = other_convert(n, a, b)
        
        
        if result is None:
            print('Ошибка! Число не соответствует выбранной системе счисления. Попробуйте снова.')
        else:
            print(f'Результат: {result}')
            
            again = input('Хотите провести ещё одно преобразование? (да/нет): ')
            if again.lower() not in ['да', 'yes', 'y', 'д']:
                break

main()