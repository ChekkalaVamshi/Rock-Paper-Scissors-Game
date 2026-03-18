import random

print("-----Welcome To Rock Paper Scissors game-----")
print()

print('''
---Winning Rules---
      1.Rock and Scissors wins Rocks
      2.Rock and Paper wins Paper
      3.paper and Scissors wins Scissors
''')

User_name=input("Enter User Name : ")

user_score=0
computer_score=0
ties=0
list=["rock","scissors","paper"]
inp=int(input("How Many rounds :"))

for i in range(0,inp):
    print("choose rock or scissors or paper")
    user_chioce=input("Enter Your chioce : ")
    computer_chioce=random.choice(list)

    if user_chioce=="rock" and computer_chioce=="scissors":
        user_score+=1
        print(f"computers chioce {computer_chioce} and user chioce {user_chioce}")
        print("rocks wins")
        print()
    elif user_chioce=="rock" and computer_chioce=="paper":
        computer_score+=1
        print(f"computers chioce {computer_chioce} and user chioce {user_chioce}")
        print("paper wins")
        print()
    elif user_chioce=="paper" and computer_chioce=="rock":
        user_score+=1
        print(f"computers chioce {computer_chioce} and user chioce {user_chioce}")
        print("paper wins")
        print()
    elif user_chioce=="paper" and computer_chioce=="scissors":
        computer_score+=1
        print(f"computers chioce {computer_chioce} and user chioce {user_chioce}")
        print("scissors wins")
        print()
    elif user_chioce=="scissors" and computer_chioce=="rock":
        computer_score+=1
        print(f"computers chioce {computer_chioce} and user chioce {user_chioce}")
        print("rock wins")
        print()
    elif user_chioce=="scissors" and computer_chioce=="paper":
        user_score+=1
        print(f"computers chioce {computer_chioce} and user chioce {user_chioce}")
        print("scissors wins")
        print()
    elif user_chioce==computer_chioce:
        print(f"computers chioce {computer_chioce} and user chioce {user_chioce}")
        print("tie")
        ties+=1


print(f'''
-----Final Results-----
    computer_score={computer_score}
    user_score={user_score}
    ties={ties}
''')

if user_score==computer_score:
    print("The Game is Tie  ")
elif user_score>computer_score:
    print(f"The winner is {User_name}")
else:
    print("The System is Winner")
        