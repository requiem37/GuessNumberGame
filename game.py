import random

secret = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input('Угадайте число от 1 до 100! У тебя есть 10 попыток: '))
    if attempts >= 9:
        print('Попытки кончились!')
        break
        
    if guess > secret:
        print('Меньше!')
        attempts += 1
    elif guess < secret:
        print('Больше!')
        attempts += 1
    else:
        attempts += 1
        print(f'Угадал! всего попыток {attempts}')
        break










 
