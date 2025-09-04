import tkinter as tk
from tkinter import messagebox

# Function to perform calculation
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operation_var.get()

        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            result = num1 / num2
        else:
            result = "Invalid Operation"

        result_label.config(text=f"Result: {result}")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")
    except ZeroDivisionError as e:
        messagebox.showerror("Math Error", str(e))

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x250")
root.configure(bg="#f0f0f0")

# Input fields
tk.Label(root, text="Enter first number:", bg="#f0f0f0").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack(pady=5)

tk.Label(root, text="Enter second number:", bg="#f0f0f0").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack(pady=5)

# Operation selection
operation_var = tk.StringVar(value='+')
tk.Label(root, text="Choose operation:", bg="#f0f0f0").pack(pady=5)
operations = ['+', '-', '*', '/']
for op in operations:
    tk.Radiobutton(root, text=op, variable=operation_var, value=op, bg="#f0f0f0").pack(anchor='w', padx=80)

# Calculate button
tk.Button(root, text="Calculate", command=calculate, bg="#4CAF50", fg="white").pack(pady=10)

# Result display
result_label = tk.Label(root, text="Result: ", bg="#f0f0f0", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

# Run the app
root.mainloop()