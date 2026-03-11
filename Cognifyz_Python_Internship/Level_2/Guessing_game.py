#Intern Name: Chinni Yugsndhar
#Task: Guessing Game

import random
number = random.randint(1,100)
while True:
    guess=int(input("guess the number(1 to 100): "))
    if(guess<number):
        print("Too Low")
    elif(guess>number):
        print("Too High")
    else:
        print("Congratulations! You guessed it right ") 
    break       