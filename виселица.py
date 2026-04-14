#виселица
import random
HANGMAN = (
    """
     ------
     |    |
     |
     |
     |
     |
     |
    ----------
    """,
    """
     ------
     |    |
     |    O
     |
     |
     |
     |
    ----------
    """,
    """
     ------
     |    |
     |    O
     |    |
     | 
     |   
     |    
    ----------
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |   
     |   
     |   
    ----------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   
     |   
     |     
    ----------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   /
     |   
     |    
    ----------
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |   
     |   
    ----------
    """
)

print('Добро пожаловать в игру "Виселица"!')
print('У вас есть 7 жизней, чтобы отгадать слово.')
print('Вы должны вводить по одной букве. Если вы угадаете букву, она будет открыта в слове. Если нет, вы потеряете жизнь и увидите часть виселицы.')
print('Если вы отгадаете слово до того, как виселица будет полностью построена, вы выиграете!')


def tips():
    animals = ['кот', 'собака', 'слон', 'тигр', 'лев']
    food = ['пицца', 'бургер', 'суши', 'паста', 'салат']
    countries = ['россия', 'сша', 'китай', 'германия', 'франция']
    professions = ['врач', 'инженер', 'учитель', 'программист', 'художник']

    print('Из какой темы вы хотите слово? (животные, еда, страны, профессии)')
    topic = input().lower()
    if topic == 'животные':
        word = random.choice(animals)
        category = 'животные'
    elif topic == 'еда':
        word = random.choice(food)
        category = 'еда'
    elif topic == 'страны':
        word = random.choice(countries)
        category = 'страны'
    elif topic == 'профессии':
        word = random.choice(professions)
        category = 'профессии'
    else:
        print('Неверная тема. Случайное слово будет выбрано.')
        word = random_word()
        category = 'случайная'
    return word, category
def random_word():
    words = ['кот', 'собака', 'слон', 'тигр', 'лев', 'пицца', 'бургер', 'суши', 'паста', 'салат', 'россия', 'сша', 'китай', 'германия', 'франция', 'врач', 'инженер', 'учитель', 'программист', 'художник']
    return random.choice(words)

def main():
    while True:
        print('Хотите подсказку для тематики слова? (да/нет)')
        hint = input().lower()
        if hint == 'да':
            word, category = tips()
        elif hint == 'нет':
            word = random_word()
            category = 'случайная'
        else:
            print('Неверный ввод. Случайное слово будет выбрано.')
            word = random_word()
            category = 'случайная'
        
        guessed = ['_'] * len(word)
        lives = 7
        used_letters = set()
        print('Начинаем игру! Удачи!')

        while lives > 0 and '_' in guessed:
            print(f'Тема: {category}')
            print(HANGMAN[7 - lives])
            print('Слово: ' + ' '.join(guessed))
            print('У вас осталось ' + str(lives) + ' жизней.')
            print('Использованные буквы: ' + ', '.join(sorted(used_letters)))
            
            guess = input('Введите букву: ').lower()
            if len(guess) != 1 or not guess.isalpha():
                print('Пожалуйста, введите одну букву.')
                continue
            if guess in used_letters:
                print('Эта буква уже была использована.')
                continue
            
            used_letters.add(guess)
            
            if guess in word:
                for i in range(len(word)):
                    if word[i] == guess:
                        guessed[i] = guess
            else:
                lives -= 1
        
        if '_' not in guessed:
            print('Поздравляем! Вы отгадали слово: ' + word)
        else:
            print(HANGMAN[7])
            print('Вы проиграли! Слово было: ' + word)
        
        print('Хотите сыграть еще раз? (да/нет)')
        if input().lower() != 'да':
            print('Спасибо за игру! До свидания!')
            break
main()