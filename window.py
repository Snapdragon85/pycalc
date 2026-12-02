import tkinter as tk

import mathp
from mathp import calculate, changeArith

def update_text():
    responce.config(text=mathp.answer)

def thebigone():
    calculate(firstNumber, secondNumber)
    update_text()

def only_numbers(new_value):
    if new_value in ("", "-", "."):
        return True
    try:
        float(new_value)
        return True
    except ValueError:
        return False

root = tk.Tk()

vcmd = (root.register(only_numbers), "%P")

root.title("PyCalc")
root.geometry("500x500")
root.maxsize(500,500)
root.minsize(500,500)

firstNumber = tk.Entry(root, validate="key", validatecommand=vcmd)
secondNumber = tk.Entry(root, validate="key", validatecommand=vcmd)

firstNumber.pack(pady=10)
secondNumber.pack(pady=10)

btnAdd = tk.Button(root, text="Add", height=5, width=10, command=lambda: changeArith(1))
btnSub = tk.Button(root, text="Sub", height=5, width=10, command=lambda: changeArith(2))
btnMul = tk.Button(root, text="Multiply", height=5, width=10, command=lambda: changeArith(3))
btnDiv = tk.Button(root, text="Divide", height=5, width=10, command=lambda: changeArith(4))

btn = tk.Button(root, text="Calculate", command=thebigone)
responce = tk.Label(root, text="Answer Will be Here")

btnAdd.place(x=0, y=100)
btnSub.place(x=140, y=100)
btnMul.place(x=280, y=100)
btnDiv.place(x=420, y=100)
btn.place(x=218, y=200)
responce.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()