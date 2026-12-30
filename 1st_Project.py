import random



computer = random.choice([1,-1,0]) 
youstr=input("Enter your choice: ")
youDict = {"w": 1,"s" : 0, "g" : -1}
reversedDict = {1:"Water", 0:"Snake", -1:"Gun"}

you = youDict[youstr]

print(f"you chose: {reversedDict[you]}\n computer chose: {reversedDict[computer]}")

if(computer==you):
    print(" Match Drawn")

else:
    if(computer==-1 and you==1):
        print("You win!")

    elif(computer==-1 and you==0):
        print("You lose!")

    elif(computer==1 and you==-1):
        print("You lose!")

    elif(computer==0 and you==-1):
            print("You lose!")

    elif(computer==1 and you==-1):
        print("You win!")

    elif(computer==1 and you==0):
        print("You lose!")

    elif(computer==-1 and you==1):
         print("you lose!")

    elif(computer==0 and you==-1):
        print("You lose!")

    elif(computer==0 and you==1):
            print("You win!")

    elif(computer==0 and you==-1):
            print("You lose!")

    elif(computer==1 and you==0):
            print("You lose!")

    elif(computer==-1 and you==0):
           print("You lose!")

    else:
         print("Something Went Wrong......")