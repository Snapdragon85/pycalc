import time

arith = 0
answer = 0

def changeArith(math):
    global arith
    arith = math

def calculate(firstNumber, secondNumber):
    global arith
    global answer
    aValue = float(firstNumber.get())
    bValue = float(secondNumber.get())
    if arith == 1:
        print("Adding")
        answer = aValue + bValue
        time.sleep(1)
    elif arith == 2:
        print("Subtracting")
        answer = aValue - bValue
        time.sleep(1)
    elif arith == 3:
        print("Multiplying")
        answer = aValue * bValue
        time.sleep(1)
    elif arith == 4:
        print("Dividing")
        if bValue == 0:
            print("ERROR: DIVIDE BY ZERO")
            answer = "cant do that"
            return 0
        answer = aValue / bValue
        time.sleep(1)