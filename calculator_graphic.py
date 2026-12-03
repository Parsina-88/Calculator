import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("320x450")
window.resizable(False,False)
window.configure(bg="#202124")

expression = ""

display = tk.Entry (
    window,
    font=("Arial", 24),
    justify="right",
    bg="#303134",
    fg="white",
    borderwidth=0
)

display.grid(
    row=0 ,
    column=0 ,
    columnspan=4 ,
    padx=10 ,
    pady=20 ,
    ipady=15 ,
    sticky="nsew"
)

def press(value):
    global expression

    expression += str(value)
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def clear():
    global expression

    expression = ""
    display.delete(0, tk.END)

def calculate():
    global expression

    try:
        allowed = "0123456789+-*/.() "

        if any(char not in allowed for char in expression):
            raise ValueError
        result = eval(
            expression,
            {"__builtins__": None},
            {}
        )

        expression = str(result)

        display.delete(0, tk.END)
        display.insert(tk.END,expression)
    except Exception:
        expression = ""
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")


buttons = [
    ("7", 1, 0), ("8", 1, 1),
    ("9", 1, 2), ("/", 1, 3),

    ("4", 2, 0), ("5", 2, 1),
    ("6", 2, 2), ("*", 2, 3),

    ("1", 3, 0), ("2", 3, 1),
    ("3", 3, 2), ("-", 3, 3),

    ("0", 4, 0), (".", 4, 1),
    ("=", 4, 2), ("+", 4, 3)
]

for text, row, column in buttons:
    if text == "=":
        command = calculate
        color = "#8ab4f8"
    else:
        command = lambda value=text: press(value)
        color = "#3c4043"

    button = tk.Button (
        window,
        text=text,
        font=("Arial", 16, "bold"),
        activebackground="#64a8fa",
        borderwidth=0,
        command=command
    )

    button.grid(
        row=row,
        column=column,
        padx=4,
        pady=4,
        sticky="nsew"
    )

clear_button = tk.Button(
    window,
    text="C",
    font=("Arial", 16),
    bg="#cf2a1b",
    fg="white",
    borderwidth=0,
    command=clear
)

clear_button.grid(
    row=5,
    column=0,
    columnspan=4,
    padx=4,
    pady=5,
    sticky="nsew",
)

for row in range(1,6):
    window.rowconfigure(row,weight=1)

for column in range(4):
    window.columnconfigure(column,weight=1)

window.mainloop()