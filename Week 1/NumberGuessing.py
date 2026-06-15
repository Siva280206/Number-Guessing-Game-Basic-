import random
def NumberGuessing(number):
    attempts = 0
    while(True):
        guess = int(input("Guess a number: "))
        attempts += 1
        if guess < number:
            print("Number is low !!") if attempts < 5 else print("Number is low !! Suggested to add :",abs(number-guess))
        elif guess > number:
            print("Number is high !!") if attempts<5 else print("Number is high !! Suggested to sub : ",abs(guess-number))
        else:
            print("Number found with hints 😅") if attempts>5 else print("Number Found!! in ",attempts,"attempts 🫡")
            break
    return 
NumberGuessing(random.randint(1,100))