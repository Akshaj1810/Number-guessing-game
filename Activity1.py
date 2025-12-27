import random
playing=True
number=str(random.randint(10,20))

print("guess the number\n")


while playing:
    guess=input("enter your best guess: \n")
    if guess==number:
        print("your guess is right")
        print("the number was \n",number)
        break
    else:
        print("take another guess")

     