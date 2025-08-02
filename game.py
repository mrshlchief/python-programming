import random
RED = '\033[91m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m'
YELLOW='\033[93m'

def stone():
    
       print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
       return "stone"
    
def scissors():
       print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
       return "scissors"

def paper():
       print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
       return "paper"

choices=[stone, scissors, paper]

comp_count=0
user_count=0

while True:
        user_ch=input("Enter the input: ")
        user_ch.lower()
        if(user_ch=="stone"):
             stone()
        elif(user_ch=="scissors"):
             scissors()
        elif(user_ch=="paper"):
             paper()
        else:
             print(YELLOW,"Invalid input !!",RESET)
             continue
        print("Your choice: ",user_ch)

        comp_ch=random.choice(choices)
        computer_move=comp_ch()
        print("Computer choice: ",computer_move)

        def winner(user,comp):
            global comp_count
            global user_count
            if(comp==user):
              print("TIE")
            elif((comp=="paper" and user=="stone")or(comp=="stone" and user=="scissors")or(comp=="scissors" and user=="paper")):
              print(RED,"Computer WINS!!",RESET)
              comp_count+=1
            else:
              print(GREEN,"You WIN !!",RESET)
              user_count+=1
            print(f"POINTS: {GREEN} USER=",user_count ,  f"{RED} COMPUTER=",comp_count,RESET)

        result= winner(user_ch,computer_move)


        nxt_ch=input("Want to continue the game??(yes/no)")
        nxt_ch.lower() 
       
        if(nxt_ch!="yes"):
            print(f"FINAL POINTS: {GREEN} USER=",user_count ,  f"{RED} COMPUTER=",comp_count,RESET)
            if(user_count>comp_count):
                 print(GREEN,"YOU WON !!")
            else:
                 print(RED,"YOU LOST !!",RESET)
            break
