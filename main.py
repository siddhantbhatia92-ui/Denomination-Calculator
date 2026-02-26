import tkinter as tk
from tkinter import messagebox

def calculate():
    amount = int(entry_amount.get())
    if amount <= 0:
        messagebox.showerror("Invalid", "Sorry an error occured")
    denomination = [1000, 500, 100, 50, 20, 10, 5, 1]
    for note in denomination:
        count = amount//note
        if count > 0:
            result_text.insert(tk.END, f"{note}:{count}\n")
            amount%=note
        



window = tk.Tk()
window.title("denomination calculator")
window.geometry("400x400")
entry_amount = tk.Entry(window)
entry_amount.pack()
btn = tk.Button(window, text = "click here", command = calculate)
btn.pack()
result_text = tk.Text(window, height = 12, width = 30)
result_text.pack()
window.mainloop()