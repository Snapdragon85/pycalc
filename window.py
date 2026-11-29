import time
import tkinter as tk

import commands

root = tk.Tk()

root.title("PyCalc")
root.geometry("500x500")
root.maxsize(500,500)
root.minsize(500,500)

firstNumber = tk.Entry(root)
secondNumber = tk.Entry(root)

firstNumber.pack(pady=10)
secondNumber.pack(pady=10)


btn = tk.Button(root, text="Calculate", command=commands.calculate)
btn.pack()

root.mainloop()