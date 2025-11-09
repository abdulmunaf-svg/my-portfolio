import tkinter as tk

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result.set(eval(str(entry.get())))
        except Exception:
            result.set("Error")
    elif text == "C":
        result.set("")
    else:
        result.set(result.get() + text)

root = tk.Tk()
root.title("Calculator 🧮")
root.geometry("300x400")

result = tk.StringVar()
entry = tk.Entry(root, textvar=result, font="Arial 20 bold")
entry.pack(fill=tk.BOTH, ipadx=8, padx=10, pady=10)

buttons = [
    "7", "8", "9", "+",
    "4", "5", "6", "-",
    "1", "2", "3", "*",
    "C", "0", "=", "/"
]

frame = tk.Frame(root)
frame.pack()

for i, btn in enumerate(buttons):
    b = tk.Button(frame, text=btn, font="Arial 18", relief="ridge", width=4, height=1)
    b.grid(row=i//4, column=i%4, padx=5, pady=5)
    b.bind("<Button-1>", click)

root.mainloop()
