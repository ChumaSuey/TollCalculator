import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sv_ttk
import darkdetect as dt
from pywinstyles import apply_theme_to_titlebar

class TollCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.rows = []  # List to store tuples of (monto_entry, cantidad_entry, row_frame)
        
        self.setup_window()
        self.setup_ui()
        
        # Add the first row immediately
        self.add_toll_row()

    def setup_window(self):
        self.root.title("Calculadora de Peajes")
        apply_theme_to_titlebar(self.root)
        sv_ttk.set_theme(dt.theme())
        
        # Configure fonts
        self.default_font = ('Segoe UI', 11)
        self.root.option_add('*TButton*Font', self.default_font)
        self.root.option_add('*TLabel*Font', self.default_font)
        self.root.option_add('*TEntry*Font', self.default_font)

        # Global bindings
        self.root.bind("<q>", lambda event: self.add_toll_row())
        self.root.bind("<w>", lambda event: self.reset_fields())
        self.root.bind("<e>", lambda event: self.remove_latest_row())
        
        # Tab navigation
        self.root.bind_all('<Tab>', self.focus_next_window)
        self.root.bind_all('<Shift-Tab>', self.focus_prev_window)

    def setup_ui(self):
        # Main container with padding
        self.main_container = ttk.Frame(self.root, padding="20 20 20 20")
        self.main_container.pack(fill='both', expand=True)

        # Title
        title_label = ttk.Label(self.main_container, text="Calculadora de Peajes", font=("Segoe UI", 18, "bold"))
        title_label.pack(pady=(0, 20))

        # Scrollable area for rows (simplified implementation using a frame for now)
        # For a truly robust infinite scroll, a Canvas + Frame approach is needed, 
        # but for this specific "quicker" request, a simple pack structure works well until it overflows.
        self.entries_frame = ttk.Frame(self.main_container)
        self.entries_frame.pack(fill='both', expand=True)

        # Totals Section (Live Update)
        self.total_frame = ttk.Frame(self.main_container, padding="0 20 0 0")
        self.total_frame.pack(fill='x')
        
        self.total_label_var = tk.StringVar(value="Total: $0.00")
        self.total_label = ttk.Label(self.total_frame, textvariable=self.total_label_var, font=("Segoe UI", 24, "bold"), foreground="#4caf50") # Greenish helper color if theme supports
        self.total_label.pack()

        # Controls
        self.button_frame = ttk.Frame(self.main_container, padding="0 20 0 0")
        self.button_frame.pack(fill='x')
        
        add_btn = ttk.Button(self.button_frame, text="Agregar [Q]", command=self.add_toll_row)
        add_btn.pack(side='left', padx=5)
        
        reset_btn = ttk.Button(self.button_frame, text="Reset [W]", command=self.reset_fields)
        reset_btn.pack(side='left', padx=5)
        
        del_btn = ttk.Button(self.button_frame, text="Borrar Último [E]", command=self.remove_latest_row)
        del_btn.pack(side='left', padx=5)

    def validate_numeric(self, P):
        if P == "": return True
        try:
            float(P)
            return True
        except ValueError:
            return False

    def on_display_change(self, *args):
        """Called whenever text in any entry changes to update the live total."""
        self.calculate_live_total()

    def add_toll_row(self, event=None):
        row_frame = ttk.Frame(self.entries_frame)
        row_frame.pack(fill='x', pady=5)
        
        # Validation wrapper
        vcmd = (self.root.register(self.validate_numeric), '%P')

        # Monto
        lbl_monto = ttk.Label(row_frame, text="Monto:")
        lbl_monto.pack(side='left', padx=(0, 5))
        
        ent_monto = ttk.Entry(row_frame, validate="key", validatecommand=vcmd, width=15)
        ent_monto.pack(side='left', padx=(0, 15))
        
        # Cantidad
        lbl_cant = ttk.Label(row_frame, text="Cantidad:")
        lbl_cant.pack(side='left', padx=(0, 5))
        
        ent_cant = ttk.Entry(row_frame, validate="key", validatecommand=vcmd, width=10)
        ent_cant.pack(side='left')
        ent_cant.insert(0, "1")  # Default to 1 for speed

        # Bindings for this row
        # Update total on change
        ent_monto.bind('<KeyRelease>', self.on_display_change)
        ent_cant.bind('<KeyRelease>', self.on_display_change)
        
        # Navigation
        ent_monto.tk_focusNext = lambda: ent_cant
        # Only bind Enter on Quantity to add new row, creating a "flow"
        ent_cant.bind('<Return>', self.add_toll_row)
        
        # If this isn't the first row, link the previous row's Quantity to this row's Monto
        if self.rows:
            prev_monto, prev_cant, prev_frame = self.rows[-1]
            prev_cant.tk_focusNext = lambda: ent_monto

        # Store row
        self.rows.append((ent_monto, ent_cant, row_frame))
        
        # Focus the new monto field
        ent_monto.focus_set()

    def remove_latest_row(self):
        if not self.rows: return
        
        monto, cant, frame = self.rows.pop()
        frame.destroy()
        self.calculate_live_total()
        
        # Focus the previous row if exists
        if self.rows:
            self.rows[-1][0].focus_set()

    def reset_fields(self):
        for monto, cant, frame in self.rows:
            frame.destroy()
        self.rows.clear()
        self.add_toll_row()
        self.calculate_live_total()

    def calculate_live_total(self):
        total = 0.0
        for ent_monto, ent_cant, _ in self.rows:
            m_str = ent_monto.get()
            c_str = ent_cant.get()
            
            if m_str and c_str:
                try:
                    m = float(m_str)
                    c = float(c_str)
                    total += m * c
                except ValueError:
                    continue # Ignore invalid intermediate parsing
        
        self.total_label_var.set(f"Total: ${total:,.2f}")

    # Standard Tab handling
    def focus_next_window(self, event):
        event.widget.tk_focusNext().focus()
        return 'break'

    def focus_prev_window(self, event):
        event.widget.tk_focusPrev().focus()
        return 'break'

if __name__ == "__main__":
    root = tk.Tk()
    app = TollCalculatorApp(root)
    root.mainloop()