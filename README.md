# Toll Calculator (Calculadora de Peajes)

A simple, fast, and sleek Python application built with `Tkinter` to calculate total toll costs dynamically. It features a modern user interface powered by `sv_ttk` and custom Windows title bar styling.

## Features

- **Dynamic Rows:** Quickly add or remove toll entry fields. Keyboard shortcuts are supported:
  - `[Q]` Add a new toll row
  - `[W]` Reset all fields
  - `[E]` Delete the latest row
- **Live Total:** The total cost auto-updates as you type.
- **Modern UI:** Uses `sv_ttk` for a sleek, dark/light-mode aware interface that feels premium.
- **Keyboard Navigation:** Easily Tab/Shift-Tab through inputs. Pressing Enter adds a new row automatically.
- **Unit Tests:** Comes with unit tests to ensure calculation and UI logic work as expected.

## Requirements

- Python 3.8+
- Requirements: `sv_ttk`, `darkdetect`

## How to Run

Just execute the main script:
```bash
python Calculator.py
```

## Creating an Executable

You can compile this program into a standalone executable using the included PyInstaller spec file:
```bash
pyinstaller TollCalc.spec
```
This will generate `TollCalc.exe` in the `dist` folder.
