import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

window =ctk.CTk()
window.title("Parsina Calculator")
window.geometry("350x520")
window.resizable(False, False)
window.configure(fg_color="#171717")

expression = ""

display = ctk.CTkEntry(
    window,
    width=310,
    height=90,
    font=("Arial", 32),
    justify="right",
    fg_color="#242424",
    text_color="white",
    border_width=0,
    corner_radius=18
)

display.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=15,
    pady=20
)

def press(value):
    global expression

    expression += str(value)

    display.delete(0,"end")
    display.insert("end", expression)

def clear():
    global expression

    expression = ""
    display.delete(0,"end")

def calculate():
    global expression

    try:
        allowed = "0123456789+-*/x÷.()"

        if any(char not in allowed for char in expression):
            raise ValueError

        expression = expression.replace("x","*").replace("÷","/")

        result = eval(
            expression,
            {"__builtins__": None},
            {}
        )

        if result == int(result):
            expression = str(int(result))
        else:
            expression = str(result)

        display.delete(0, "end")
        display.insert("end", expression)

    except Exception:
        expression = ""
        display.delete(0, "end")
        display.insert("end", "Error")

buttons = [
    ("C",1,0), ("(",1,1), (")",1,2), ("÷",1,3),

    ("7",2,0), ("8",2,1), ("9",2,2), ("x",2,3),

    ("4",3,0), ("5",3,1), ("6",3,2), ("-",3,3),

    ("1",4,0), ("2",4,1), ("3",4,2), ("+",4,3),

    (".",5,0), ("0",5,1), ("=",5,2)
]

for text, row, column, in buttons:
    if text == "C":
        command = clear
        color = "#d94b4b"

    elif text == "=":
        command = calculate
        color = "#2878e5"

    elif text in ["+","-","x","÷"]:
        command = lambda value=text:press(value)
        color = "#e58a32"

    else:
        command = lambda value=text:press(value)
        color = "#333333"

    button = ctk.CTkButton(
        window,
        text=text,
        width=70,
        height=65,
        corner_radius=20,
        font=("Arial", 20,"bold"),
        fg_color=color,
        hover_color="#555555",
        text_color="white",
        command=command
    )

    button.grid(
        row=row,
        column=column,
        padx=4,
        pady=5
    )

for column in range(4):
    window.grid_columnconfigure(column,weight=0, uniform="buttons")

    window.mainloop ()