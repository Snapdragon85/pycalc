import time

arith = 0

def changeArith(math):
    global arith
    arith = math

def calculate(firstNumber, secondNumber):
    global arith
    aValue = int(firstNumber.get())
    bValue = int(secondNumber.get())
    if arith == 1:
        print("Adding")
        answer = aValue + bValue
        print(answer)
    elif arith == 2:
        print("Subtracting")
        answer = aValue - bValue
        print(answer)
    elif arith == 3:
        print("Multiplying")
        answer = aValue * bValue
        print(answer)
    elif arith == 4:
        print("Dividing")
        answer = aValue / bValue
        print(answer)