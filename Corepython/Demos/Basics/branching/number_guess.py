import random
num=random.randint(1,10)
val=int(input("guess nummber:"))
if(num==val):
    print("you won")
else:
    print("better luck next time")