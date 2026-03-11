#Intern Name: Chinni Yugsndhar
#Task:  Number Guesser
import random
number=random.randint(1,100)
guess=int(input("Guess a number(1 to 100): "))
if(guess==number):
    print("correct number")
elif(guess<number):
    print("too Low! the number was: ", number)
else:
    print("too High! the number was: ", number)        
