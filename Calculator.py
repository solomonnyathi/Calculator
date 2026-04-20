import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]
row_count = len(button_values)
column_count = len(button_values[0])

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

# Window setup
window = tkinter.Tk()
window.title("Calculator")
window.resizable(True, True)
window.configure(bg=color_black)

frame = tkinter.Frame(window, bg=color_black)
frame.pack()


label = tkinter.Label(frame, text="0", font=("Arial", 35), background=color_black, foreground=color_white, anchor="e", padx=10, pady=20)
label.grid(row=0, column=0, columnspan=column_count, sticky="we")


A = "0"
operator = None
B = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        return str(int(num))
    return str(num)

def clear_all():
    global A, B, operator
    A = "0"
    B = None
    operator = None
    label["text"] = "0"

def button_clicked(value):
    global A, B, operator
    current = label["text"]
    
    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = current
                numA, numB = float(A), float(B)
                if operator == "+": result = numA + numB
                elif operator == "-": result = numA - numB
                elif operator == "×": result = numA * numB
                elif operator == "÷": result = numA / numB
                label["text"] = remove_zero_decimal(result)
                operator = None
        else:
            operator = value
            A = current
            label["text"] = "0"
            
    elif value in top_symbols:
        if value == "AC":
            clear_all()
        elif value == "+/-":
            label["text"] = remove_zero_decimal(float(current) * -1)
        elif value == "%":
            label["text"] = remove_zero_decimal(float(current) / 100)
    else:
        if value == ".":
            if "." not in current:
                label["text"] += "."
        elif value in "0123456789":
            label["text"] = value if current == "0" else current + value


for row in range(row_count):
    for column in range(column_count):
    
        value = button_values[row][column] 
        
    
        button = tkinter.Button(frame, text=value, font=("Arial", 20), width=5, height=2, 
                                command=lambda v=value: button_clicked(v), borderwidth=0)
        
        if value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        else:
            button.config(foreground=color_white, background=color_dark_gray)
            
        button.grid(row=row+1, column=column, padx=1, pady=1, sticky="nsew")


window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()


window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()