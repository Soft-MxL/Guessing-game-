import  random
game=input("Do you want to play a guessing game yes(y) or no(n)?  ")
zz=(random.randint(1,10))

while game=="y":
    pr=input("What is your  value from 1-10:  ")
    jj=int(pr)
    if jj==zz:
        print("You win🥳🥳🎉🎉🎉🎉✨✨✨")
        print(f"The aswer is {zz}")
        game=input("Do you want to play a guessing game yes(y) or no(n)?  ")
        zz=(random.randint(1,10))
    else:
        print("You are wrong😛😛😜😜😝😝")
        print(f"The aswer is {zz}")
        game=input("Do you want to play a guessing game yes(y) or no(n)?  ")
        zz=(random.randint(1,10))

else:
      print("Ok no game for you")
