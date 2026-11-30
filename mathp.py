import time

arith = 0
answer = 0

def changeArith(math):
    global arith
    arith = math

def calculate(firstNumber, secondNumber):
    global arith
    global answer
    aValue = int(firstNumber.get())
    bValue = int(secondNumber.get())
    if arith == 1:
        print("Adding")
        answer = aValue + bValue
        time.sleep(2)
        print(answer)
    elif arith == 2:
        print("Subtracting")
        answer = aValue - bValue
        time.sleep(2)
        print(answer)
    elif arith == 3:
        print("Multiplying")
        answer = aValue * bValue
        time.sleep(2)
        print(answer)
    elif arith == 4:
        print("Dividing")
        if bValue == 0:
            print("ERROR: DIVIDE BY ZERO")
            return 0
        answer = aValue / bValue
        time.sleep(2)
        print(answer)