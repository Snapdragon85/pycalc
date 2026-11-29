import time
import tkinter as tk

root = tk.Tk()

root.title("PyCalc")
root.geometry("500x500")
root.maxsize(500,500)
root.minsize(500,500)

firstNumber = tk.Entry(root)
secondNumber = tk.Entry(root)

firstNumber.pack(pady=10)
secondNumber.pack(pady=10)

def calculate():
    aValue = firstNumber.get()
    bValue = secondNumber.get()

btnAdd = tk.Button(root, text="+", height=5, width=10)
btnSub = tk.Button(root, text="-", height=5, width=10)
btnMul = tk.Button(root, text="x", height=5, width=10)
btnDiv = tk.Button(root, text="÷", height=5, width=10)

btn = tk.Button(root, text="Calculate", command=calculate)
btnAdd.place(x=0, y=100)
btnSub.place(x=140, y=100)
btnMul.place(x=280, y=100)
btnDiv.place(x=420, y=100)
btn.place(x=218, y=200)

root.mainloop()