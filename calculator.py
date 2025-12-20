from itertools import repeat
from unittest import case




#function to make sure that the user entered only numbers
def get_integer(var):
    while True:
        x = input(var)
        if x.strip() == "":
            print("please enter a number, not empty !!")
            continue
        try:
            x = int(x)
            return x
        except Exception:
            print("enter valid number !!")



#=================================================================================================#

#function to make sure that the user entered correct operator
def get_operator(var) :
    while True :
        x = input(var)
        if x =="+" or x=="-" or x=="*" or x=="/" or x=="^":
            return x
        else:
            print("enter valid operator !!")





#=================================================================================================#

# functions of the basic operation

# function to add 2 numbers
def add(a,b):
    print("the answer is : " , end="")
    print(a+b)


# function to subtract 2 numbers
def sub(a,b):
    print("the answer is : " , end="")
    print(a-b)

# function to multiply 2 numbers
def mul(a,b):
    print("the answer is : " , end="")
    print(a*b)

# function to divide 2 numbers
def div(a,b):
    if b != 0:
        print("the answer is : " , end="")
        print(a/b)
    else:
        print("cannot divide by 0")

# function to get the square root of a number
def root(a) :
    print("the answer is : " , end="")
    print(a**0.5)


#=================================================================================================#

#main code

print("Welcome to python calculator v1.0")
print("+ to add , - to sub , * to multiply , / to divide  , ^ to find square root")
while True:

    start = input("press ENTER to start")

    if start =="":
        break
    else:
        continue


while True:
    a= get_integer("enter the first number :")
    op=get_operator("enter operator :")
    if op =="^":
        root(a)
    else:
        b= get_integer("enter the second number :")
        match op:
            case "+":
                add(a, b)
            case "-":
                sub(a, b)
            case "*":
                mul(a, b)
            case "/":
                div(a, b)
    repeat =input("press ENTER to continue , press Q to exit")

    if repeat =="" :
        continue
    elif repeat =="q" or repeat =="Q" :
        print("Good bye")
        break


