import random
x=1
answer = random.randint(1, 100)
while x<10:
    guess = int(input('guess='))
    print('Your guess is',guess)
    if guess == answer :
        print('Good guess')
        break
    elif guess < answer:
        print('Too low')
        continue
    else:
        print('Too high')
        continue