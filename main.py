'''
1 is for snake
-1 for water
0 for gun
'''
import random
computer = random.choice([-1,0,1])
youstr =input("Enter your choice: ")
youDict = {"s" : 1, "w" : -1, "g": 0} 

reversedict = {1 : "Snake", -1 : "Water", 0 : "Gun"}

you = youDict[youstr]
#By now wwe have two numbers(variables), you and computer 

print(f"you choose {reversedict[you]} \nComputer choose {reversedict[computer]}")
#we uses reversedictas as variable for telling what you are choosing

if (computer == you):
    print("Its a Draw")
    print("Play again")
else:


    if (computer== -1) and (you ==1):
        print("You Win!!")
    elif(computer== -1) and (you ==0): 
        print("You lose!!")   
    elif(computer== 1) and (you == -1): 
        print("You lose!!")   
    elif(computer== 1) and (you == 0): 
        print("You Win!!")   
    elif(computer== 0) and (you == 1): 
        print("You lose!!")  
    elif(computer== 0) and (you == -1): 
        print("You Win!!") 

    else:
        print("something went wrong")    