import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        dob = datetime(year, month, day)
        today = datetime.today()

        # Calculate age
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        result_var.set(f"Your age is: {age} years")
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for date, month, and year.")

# GUI setup
root = tk.Tk()
root.title("Age Calculator")
root.geometry("300x250")
root.resizable(True, True)

# Input labels and fields
ttk.Label(root, text="Enter Date of Birth").pack(pady=10)

ttk.Label(root, text="Day:").pack()
day_entry = ttk.Entry(root)
day_entry.pack()

ttk.Label(root, text="Month:").pack()
month_entry = ttk.Entry(root)
month_entry.pack()

ttk.Label(root, text="Year:").pack()
year_entry = ttk.Entry(root)
year_entry.pack()

# Calculate button
ttk.Button(root, text="Calculate Age", command=calculate_age).pack(pady=15)

# Result display
result_var = tk.StringVar(value="Your age is: ")
ttk.Label(root, textvariable=result_var, foreground="green").pack()

# Run the app
root.mainloop()