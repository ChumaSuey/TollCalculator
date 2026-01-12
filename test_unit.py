import pytest
import tkinter as tk
from Calculator import TollCalculatorApp

@pytest.fixture
def app():
    root = tk.Tk()
    # Prevent the window from actually showing up during tests if possible, 
    # though Tkinter tests usually need a display or headless setup.
    # We just instantiate the app.
    app = TollCalculatorApp(root)
    yield app
    try:
        root.destroy()
    except tk.TclError:
        pass

def test_initial_state(app):
    # Should start with 1 row
    assert len(app.rows) == 1
    
    # Check default quantity is "1"
    monto_entry, cant_entry, _ = app.rows[0]
    assert cant_entry.get() == "1"
    
    # Check total is 0 initially
    assert app.total_label_var.get() == "Total: $0.00"

def test_add_toll_row(app):
    initial_count = len(app.rows)
    app.add_toll_row()
    assert len(app.rows) == initial_count + 1
    
    # Check focus is on the new row's monto entry
    # (Testing focus in unit tests can be tricky, skipping explicit focus assertion for robustness)

def test_calculation_logic(app):
    # Row 1: 10 * 1 = 10
    monto1, cant1, _ = app.rows[0]
    monto1.insert(0, "10")
    # Trigger calculation manually since we aren't simulating keypress events fully
    app.calculate_live_total()
    assert app.total_label_var.get() == "Total: $10.00"
    
    # Add Row 2: 5 * 2 = 10
    app.add_toll_row()
    monto2, cant2, _ = app.rows[1]
    monto2.insert(0, "5")
    cant2.delete(0, tk.END)
    cant2.insert(0, "2")
    
    app.calculate_live_total()
    
    # Total should be 20
    assert app.total_label_var.get() == "Total: $20.00"

def test_reset(app):
    app.rows[0][0].insert(0, "100")
    app.add_toll_row()
    app.calculate_live_total()
    assert len(app.rows) == 2
    
    app.reset_fields()
    
    assert len(app.rows) == 1
    assert app.total_label_var.get() == "Total: $0.00"
