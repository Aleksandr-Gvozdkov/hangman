from random import choice

word_list = [
    "окно", "дорога", "книга", "ветер", "яблоко",
    "город", "река", "время", "дерево", "птица",
    "камень", "облако", "письмо", "звезда", "музыка",
    "мост", "ключ", "тень", "волна", "свеча"
]

rus_letters = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'

def get_word():
	return choice(word_list)


# функция получения текущего состояния
def display_hangman(tries):
    stages = [  # финальное состояние: голова, торс, обе руки, обе ноги
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / \\
                   -
                ''',
                # голова, торс, обе руки, одна нога
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / 
                   -
                ''',
                # голова, торс, обе руки
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |      
                   -
                ''',
                # голова, торс и одна рука
                '''
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                ''',
                # голова и торс
                '''
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                ''',
                # голова
                '''
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                ''',
                # начальное состояние
                '''
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
                '''
    ]
    return stages[tries]
   
    
def play(word):
	tries = 6
	guessed_letters = []
	print('Давайте играть в виселицу!')
	print(display_hangman(tries))
	word_list = list(word)
	new_word_list = ['*'] * len(word_list)
	print(''.join(new_word_list))
	while True:
		letter = input('Введите букву\n').strip().lower()
		if letter not in rus_letters or len(letter) != 1:
			print('Ошибка! Введите одну русскую букву')
			continue
		if letter in guessed_letters:
			print('Ошибка! Вы уже называли эту букву')
			continue
		guessed_letters.append(letter)
		if letter in word:
			print('Вы угадали!')
			for i in range(len(word_list)):
				if word_list[i] == letter:
					new_word_list[i] = letter
			print(''.join(new_word_list))
		else:
			tries -= 1
			print('Неверно!')
			print(display_hangman(tries))
		if '*' not in new_word_list and tries > 0:
			print('Вы победили!')
			break
		elif tries == 0:
			print(f"Вы проиграли. Загаданное слово: {word}")
			break
			
while True:
    word = get_word()
    play(word)

    again = input('Хотите сыграть ещё раз? (да/нет): ').strip().lower()
    if again != 'да':
        print('Спасибо за игру! До встречи.')
        break

	