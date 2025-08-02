RED = '\033[91m'
GREEN = '\033[92m'
BLUE = '\033[94m'
RESET = '\033[0m' 
YELLOW='\033[93m'
def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def div(n1,n2):
    return n1/n2
def mul(n1,n2):
    return n1*n2
while True:
    try:
         n1=float(input("Enter the first number: "))
    except ValueError:
         print(RED,"!!! Invalid Input. Enter numeric values as input !!!",RESET)
         continue

    while True:
        choice=input("Enter your choice of operation to be performed (+,-,/,*): ")
        try:
             n2=float(input("Enter the second number: "))
        except ValueError:
            print(RED,"!!! Invalid Input. Enter numbers as input !!!",RESET)
            continue
        print(f"Your calculation: {n1} {choice} {n2} = ", end='')
        if choice=='+':
            res=add(n1,n2)
            print(GREEN,res,RESET)
        elif choice=='-':
            res=sub(n1,n2)
            print(GREEN,res,RESET)
        elif choice=='/':
            res=div(n1,n2)
            print(GREEN,res,RESET)
        elif choice=='*':
            res=mul(n1,n2)
            print(GREEN,res,RESET)
        else:
            print(RED,"!!! Invalid Choice. Please enter the correct symbol !!!",RESET)
            continue
        nxt_choice=input(YELLOW,"Want to continue the calculation(yes/no): ",RESET)
        if nxt_choice=='yes':
            n1=res
            continue
    
