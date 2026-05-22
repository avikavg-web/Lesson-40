import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())
        
        dob = date(year, month, day)
        today = date.today()
        
        if dob > today:
            raise ValueError
            
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        label_result.config(text=f"Age: {age} years old", fg="green")
    except ValueError:
        messagebox.showerror("Invalid Date", "Please enter a valid past date.")
        label_result.config(text="Age: Error", fg="red")

root = tk.Tk()
root.title("Age Calculator")
root.geometry("320x250")
root.resizable(False, False)

root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=2)

label_day = tk.Label(root, text="Day (DD):")
label_day.grid(row=0, column=0, padx=10, pady=10, sticky="e")
entry_day = tk.Entry(root)
entry_day.grid(row=0, column=1, padx=10, pady=10, sticky="w")

label_month = tk.Label(root, text="Month (MM):")
label_month.grid(row=1, column=0, padx=10, pady=10, sticky="e")
entry_month = tk.Entry(root)
entry_month.grid(row=1, column=1, padx=10, pady=10, sticky="w")

label_year = tk.Label(root, text="Year (YYYY):")
label_year.grid(row=2, column=0, padx=10, pady=10, sticky="e")
entry_year = tk.Entry(root)
entry_year.grid(row=2, column=1, padx=10, pady=10, sticky="w")

btn_calculate = tk.Button(root, text="Calculate Age", command=calculate_age, bg="#008CBA", fg="white")
btn_calculate.grid(row=3, column=0, columnspan=2, pady=15)

label_result = tk.Label(root, text="Age: ", font=("Arial", 12, "bold"))
label_result.grid(row=4, column=0, columnspan=2, pady=10)

root.mainloop()