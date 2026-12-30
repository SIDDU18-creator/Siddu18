import random
guess=random.randint(1,1000)
num=int(input("Enter a number from 1 to 1000:"))
if guess!=num:
    print("Oops!, It's not correct. Try again!")
    print("It is ",guess)
else:
    print("You guess the correct Number!!!")