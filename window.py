import tkinter as tk

from mathp import calculate, changeArith
from mathp import answer

def update_text(whatever):
    responce.config(text=whatever)

def thebigone():
    calculate(firstNumber, secondNumber)
    update_text(answer)

root = tk.Tk()

root.title("PyCalc")
root.geometry("500x500")
root.maxsize(500,500)
root.minsize(500,500)

firstNumber = tk.Entry(root)
secondNumber = tk.Entry(root)

firstNumber.pack(pady=10)
secondNumber.pack(pady=10)

btnAdd = tk.Button(root, text="+", height=5, width=10, command=lambda: changeArith(1))
btnSub = tk.Button(root, text="-", height=5, width=10, command=lambda: changeArith(2))
btnMul = tk.Button(root, text="x", height=5, width=10, command=lambda: changeArith(3))
btnDiv = tk.Button(root, text="÷", height=5, width=10, command=lambda: changeArith(4))

btn = tk.Button(root, text="Calculate", command=thebigone)
responce = tk.Label(root, text="Answer Will be Here")

btnAdd.place(x=0, y=100)
btnSub.place(x=140, y=100)
btnMul.place(x=280, y=100)
btnDiv.place(x=420, y=100)
btn.place(x=218, y=200)
responce.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()