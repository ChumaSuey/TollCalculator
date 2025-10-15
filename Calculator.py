import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sv_ttk as svttk
import darkdetect as dt
from pywinstyles import apply_theme_to_titlebar  # Import the function

# In one of my jobs i do administrative tasks, one of them is counting the tolls of our vehicles
# Each toll is a different amount, and each vehicle has a different quantity of peajes(travels)
# This is a multiplicative operation, so we can calculate the total tolls as a sum of all tolls * quantity

# Global variables that will work as lists
# Montos will be the tolls, and cantidades will be quantities of travels for each toll with that price.
montos = []
cantidades = []

# Validation function to allow only numeric input
def validate_numeric_input(P):
    if P.isdigit() or P == "":
        return True
    return False

# Add new toll fields (function)
def add_toll_fields():
    frame = ttk.Frame(root)
    frame.pack(fill='x', padx=5, pady=4)
    
    new_label_monto = ttk.Label(frame, text="Monto:", font=default_font)
    new_label_monto.pack(side='left')

    new_entry_monto = ttk.Entry(frame, 
                             validate="key", 
                             validatecommand=(root.register(validate_numeric_input), '%P'),
                             font=default_font)
    new_entry_monto.pack(side='left', padx=5, pady=2)

    new_label_cantidad = ttk.Label(frame, text="Cantidad de peajes:", font=default_font)
    new_label_cantidad.pack(side='left')

    new_entry_cantidad = ttk.Entry(frame, 
                             validate="key", 
                             validatecommand=(root.register(validate_numeric_input), '%P'),
                             font=default_font)
    new_entry_cantidad.pack(side='left', padx=5, pady=2)

    # Add to our tracking lists
    montos.append(new_entry_monto)
    cantidades.append(new_entry_cantidad)

    # Set tab order
    if len(montos) > 1:
        montos[-2].tk_focusNext = lambda: new_entry_monto
        cantidades[-2].tk_focusNext = lambda: new_entry_monto

    new_entry_monto.tk_focusNext = lambda: new_entry_cantidad
    new_entry_cantidad.tk_focusNext = lambda: montos[0] if len(montos) == 1 else montos[1]

    # Set focus to the new monto field
    new_entry_monto.focus_set()

    return frame

# Calculate the total tolls (function)
def calculate_total_tolls():
    # Check if any of the values in montos and cantidades are empty (validation)
    if any(not entry_monto.get() or not entry_cantidad.get() for entry_monto, entry_cantidad in zip(montos, cantidades)):
        messagebox.showwarning("Empty values", "Please enter values for all tolls and quantities.")
        return
    # Calculate the total tolls
    total = sum(float(monto.get()) * int(cantidad.get()) for monto, cantidad in zip(montos, cantidades))
    messagebox.showinfo("Total de peajes", f"El total de peajes es: {total}")

# Reset the fields (function)
def reset_fields():
    for entry_monto in montos:
        entry_monto.delete(0, tk.END)
    for entry_cantidad in cantidades:
        entry_cantidad.delete(0, tk.END)

    # Remove any additional toll fields
    for widget in root.winfo_children():
        if widget not in [title_label, button_frame]:
            widget.destroy()

    # Reset the montos and cantidades lists
    montos.clear()
    cantidades.clear()

    # Add a new toll field (with default values)
    add_toll_fields()

# Function to remove the latest added toll fields
def remove_latest_toll_fields():
    if montos and cantidades:  # Check if there are toll fields to remove
        # Remove the last toll field widgets
        latest_monto = montos.pop()
        latest_cantidad = cantidades.pop()
        latest_monto.destroy()
        latest_cantidad.destroy()
    else:
        messagebox.showinfo("No tolls to remove", "There are no toll fields to remove.")

# All buttons have a root bind so that they work with the keyboard
# Also within the Text labels, between [ ] is the keyboard shortcut indicated
# Create the main window
root = tk.Tk()
apply_theme_to_titlebar(root)
svttk.set_theme(dt.theme())
root.title("Calculadora de peajes")
root.bind("<Return>", lambda event: calculate_total_tolls())

# Configure fonts
default_font = ('Segoe UI', 11)  # Increased from default 9 to 11
root.option_add('*TButton*Font', default_font)
root.option_add('*TLabel*Font', default_font)
root.option_add('*TEntry*Font', default_font)

# Configure tab behavior for the root window
def focus_next_window(event):
    event.widget.tk_focusNext().focus()
    return 'break'

def focus_prev_window(event):
    event.widget.tk_focusPrev().focus()
    return 'break'

root.bind_all('<Tab>', focus_next_window)
root.bind_all('<Shift-ISO_Left_Tab>', focus_prev_window)
root.bind_all('<Shift-Tab>', focus_prev_window)

# Title label
title_label = ttk.Label(root, text="Calculadora de peajes", font=("Helvetica", 18, "bold"))  # Increased from 16 to 18
title_label.pack(pady=15)  # Increased padding

# Button frame
button_frame = ttk.Frame(root)
button_frame.pack(pady=15)  # Increased padding

# Button to add new toll fields
add_button = ttk.Button(button_frame, text="Agregar Peaje [Q]", command=add_toll_fields, padding=5)  # Added padding
add_button.pack(side='left', padx=5)
root.bind("<q>", lambda event: add_toll_fields())

# Button to calculate total tolls
calculate_button = ttk.Button(button_frame, text="Calcular Total [ENTER]", command=calculate_total_tolls)
calculate_button.pack(side='left', padx=5)

# Button to reset fields
reset_button = ttk.Button(button_frame, text="Reset [W]", command=reset_fields)
reset_button.pack(side='left', padx=5)
root.bind("<w>", lambda event: reset_fields())

# Button to remove the latest toll fields
remove_button = ttk.Button(button_frame, text="Remove [E]", command=remove_latest_toll_fields)
remove_button.pack(side='left', padx=5)
root.bind("<e>", lambda event: remove_latest_toll_fields())

# Add initial toll field
add_toll_fields()

if __name__ == "__main__":
    root.mainloop()

# Note: The reset button makes the toll/monto to be a cleaned single entry.