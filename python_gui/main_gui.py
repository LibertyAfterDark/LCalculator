import tkinter as tk
from tkinter import messagebox
import math

def start_gui(c_lib, c_result_ptr):
    
    # Main Window
    root = tk.Tk()
    root.title("LCalculator v0.5")
    root.geometry("320x500")
    root.config(bg="#f3f4f6")

    # Upper Result Row
    expression_var = tk.StringVar(value="")
    expression_label = tk.Label(
        root,
        textvariable = expression_var,
        font=("Segoe UI", 16),
        anchor = "e",
        bg="#f3f4f6",
        fg="#6b7280",
        padx=15,
        pady=5
    )
    expression_label.grid(row=0, column=0, columnspan=4, sticky="we")

    # Bottom Result Row
    result_var = tk.StringVar(value="0")
    result_label = tk.Label(
        root,
        textvariable = result_var,
        font=("Segoe UI", 36, "bold"),
        anchor = "e",
        bg="#f3f4f6",
        fg="#000000",
        padx=15,
        pady=10
    )
    result_label.grid(row=1, column=0, columnspan=4, sticky="we")

    # Variables Used For Calculation
    current_number = ""
    first_operand = None
    last_operation = None
    symbol = ""
    is_result_shown = False

    # Updating The Bottom Display
    def update_result_display():
        nonlocal is_result_shown
        if is_result_shown:
            return
            
        display_text = ""
        
        # If The First Operand Is Set And An Operation Is Chosen, Convert first_operand To A String, Stripping Unnecessary Zeros/Decimals
        if first_operand is not None and last_operation is not None:
            first_str = f"{first_operand:g}" if first_operand is not None else ""
            display_text = f"{first_str} {symbol} {current_number}"
        elif current_number:
            display_text = current_number
        else:
            display_text = "0"
            
        result_var.set(display_text)
        
    # When The User Clicks The Button
    def button_click(char):
        nonlocal current_number, first_operand, last_operation, is_result_shown
        
        # If The Result Of The Previous Operation Is Shown, Pressing A New Number Starts A New Operation
        if is_result_shown:
            current_number = ""
            first_operand = None
            last_operation = None
            expression_var.set("")
            is_result_shown = False

        if char == '.' and '.' in current_number:
            return

        current_number += char
        update_result_display()

    # Backspace Function (Deleting The Last Character)
    def backspace():
        nonlocal current_number
        if current_number:
            current_number = current_number[:-1]
        update_result_display()

    # Clear Entry Function
    def clear_entry():
        nonlocal current_number
        current_number = ""
        update_result_display()


    # Clearing All Function
    def clear_all():
        nonlocal current_number, first_operand, last_operation, symbol, is_result_shown
        current_number = ""
        first_operand = None
        last_operation = None
        symbol = ""
        is_result_shown = False
        result_var.set("0")
        expression_var.set("")

    # Setting The Symbol And Preparing For The Next Operand
    def set_operation(op, sym):
        nonlocal current_number, first_operand, last_operation, symbol, is_result_shown
        try:
            # If The Result Is Already Shown, Use The Result As The First Operand Of The New Operation
            if is_result_shown and first_operand is not None:
                pass
            elif current_number:
                if first_operand is not None and last_operation is not None:
                    calculate()
                if not is_result_shown:
                    first_operand = float(current_number)
                current_number = ""
            elif first_operand is None:
                first_operand = 0.0
            last_operation = op
            symbol = sym
            is_result_shown = False
            expression_var.set("")
            update_result_display()
        except ValueError:
            messagebox.showerror("Error", "Invalid Input")

    # Calculate Function
    def calculate():
        nonlocal current_number, first_operand, last_operation, symbol, is_result_shown
        if is_result_shown:
            return   
        try:
            if first_operand is not None and current_number != "" and last_operation is not None:
                a = first_operand
                b = float(current_number)
                
                # Calling The C Functions ve Assigning The Symbol
                if last_operation == "add":
                    c_lib.add(a, b)
                    op_symbol = "+"
                elif last_operation == "subtract":
                    c_lib.subtract(a, b)
                    op_symbol = "−"
                elif last_operation == "multiply":
                    c_lib.multiply(a, b)
                    op_symbol = "×"
                elif last_operation == "divide":
                    c_lib.divide(a, b)
                    op_symbol = "÷"
                else:
                    return

                result = c_result_ptr.value

                # Showing The Full Operation On Upper Result Row
                expression_var.set(f"{a:g} {op_symbol} {b:g} =")

                # Result In Undefined Cases
                if math.isnan(result) or math.isinf(result):
                    result_var.set("Undefined")
                else:
                    result_var.set(f"{result:g}")  # Showing The Result At The Bottom Row 

                # Using The Result As The First Operand For The Next Operation
                first_operand = result
                current_number = "" 
                is_result_shown = True
                
            elif current_number != "" and first_operand is None:
                first_operand = float(current_number)
                expression_var.set(f"{first_operand:g} =")
                result_var.set(f"{first_operand:g}")
                current_number = ""
                is_result_shown = True
                
        except Exception as e:
            messagebox.showerror("Error", f"An error occured: {e}")
            clear_all()  # Clear All In Case Of An Error


    # Style Of Buttons
    button_style = {
        "font": ("Segoe UI", 14),
        "width": 5,
        "height": 2,
        "bg": "#ffffff",
        "activebackground": "#dbeafe",
        "bd": 0,
        "relief": "flat"
    }
    
    # Create Buttons
    def create_button(text, row, col, command=None, bg=None, fg="#000000"):
        b = tk.Button(root, text=text, command=command, fg=fg, **button_style)
        if bg:
            b.config(bg=bg)
        b.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

    # Creating Button Layout
    create_button("", 2, 0)
    create_button("CE", 2, 1, clear_entry)
    create_button("C", 2, 2, clear_all)
    create_button("⌫", 2, 3, backspace)
    create_button("7", 3, 0, lambda: button_click("7"))
    create_button("8", 3, 1, lambda: button_click("8"))
    create_button("9", 3, 2, lambda: button_click("9"))
    create_button("÷", 3, 3, lambda: set_operation("divide", "÷"))
    create_button("4", 4, 0, lambda: button_click("4"))
    create_button("5", 4, 1, lambda: button_click("5"))
    create_button("6", 4, 2, lambda: button_click("6"))
    create_button("×", 4, 3, lambda: set_operation("multiply", "×"))
    create_button("1", 5, 0, lambda: button_click("1"))
    create_button("2", 5, 1, lambda: button_click("2"))
    create_button("3", 5, 2, lambda: button_click("3"))
    create_button("−", 5, 3, lambda: set_operation("subtract", "−"))
    create_button("0", 6, 0, lambda: button_click("0"))
    create_button(".", 6, 1, lambda: button_click("."))
    create_button("=", 6, 2, calculate, "#2563eb", "white")
    create_button("+", 6, 3, lambda: set_operation("add", "+"))
    
    
    for i in range(7):
        root.rowconfigure(i, weight=1)
    for i in range(4):
        root.columnconfigure(i, weight=1)

    root.mainloop()
