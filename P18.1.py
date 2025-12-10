from tkinter import *

# Calculation & helper functions 

def clear_error(kelvin_txt, error_txt):
    """Clear error box and reset Kelvin background."""
    error_txt.config(state='normal')
    error_txt.delete(0, "end")
    error_txt.config(state='readonly')
    kelvin_txt.config(bg="white")


def calc_temps(kelvin_txt, celsius_txt, fahren_txt, error_txt):
    """Validate Kelvin and convert to Celsius & Fahrenheit."""
    # Remove any previous error
    clear_error(kelvin_txt, error_txt)

    raw_k = kelvin_txt.get().strip()

    # Validation rules 
    if raw_k == "":
        show_error("Kelvin value cannot be blank.", kelvin_txt, error_txt, celsius_txt, fahren_txt)
        return

    try:
        k = float(raw_k)
    except ValueError:
        show_error("Kelvin must be a number.", kelvin_txt, error_txt, celsius_txt, fahren_txt)
        return

    if k == 0:
        show_error("Kelvin cannot be zero.", kelvin_txt, error_txt, celsius_txt, fahren_txt)
        return

    if k < 0:
        show_error("Kelvin cannot be negative.", kelvin_txt, error_txt, celsius_txt, fahren_txt)
        return

    # Passed validation: do conversions 
    c = k - 273.15
    f = (9/5) * (k - 273) + 32

    celsius_txt.delete(0, "end")
    fahren_txt.delete(0, "end")

    celsius_txt.insert(0, f"{c:.2f}")
    fahren_txt.insert(0, f"{f:.2f}")


def show_error(msg, kelvin_txt, error_txt, celsius_txt, fahren_txt):
    """Display error message and highlight Kelvin box."""
    kelvin_txt.config(bg="misty rose")
    celsius_txt.delete(0, "end")
    fahren_txt.delete(0, "end")

    error_txt.config(state='normal')
    error_txt.delete(0, "end")
    error_txt.insert(0, msg)
    error_txt.config(state='readonly')


def clear_all(kelvin_txt, celsius_txt, fahren_txt, error_txt):
    """Clear all textboxes."""
    kelvin_txt.config(bg="white")
    kelvin_txt.delete(0, "end")
    celsius_txt.delete(0, "end")
    fahren_txt.delete(0, "end")

    error_txt.config(state='normal')
    error_txt.delete(0, "end")
    error_txt.config(state='readonly')

    kelvin_txt.focus_set()

# Window and widget creation (like slides) 

def createwinmain():
    winmain = Tk()
    winmain.geometry('420x260')
    winmain.configure(bg='lightgrey')
    winmain.title("Temperature Conversion")

    # big title label
    txt = Label(winmain,
                font=("Arial Bold", 18),
                text="Temperature Conversion",
                bg='lightgrey')
    txt.grid(row=0, column=0, columnspan=3, pady=10)
    return winmain, txt


def labeltxts(winmain):
    """Create all labels and textboxes; return the entries."""
    # Kelvin
    kelvin_lbl = Label(winmain, font=("Arial", 12),
                       text="Kelvin:", bg='lightgrey')
    kelvin_lbl.grid(row=1, column=0, sticky="e", padx=10, pady=5)

    kelvin_txt = Entry(winmain, width=20, font=("Arial", 12))
    kelvin_txt.grid(row=1, column=1, padx=10, pady=5)

    # Celsius
    celsius_lbl = Label(winmain, font=("Arial", 12),
                        text="Celsius:", bg='lightgrey')
    celsius_lbl.grid(row=2, column=0, sticky="e", padx=10, pady=5)

    celsius_txt = Entry(winmain, width=20, font=("Arial", 12))
    celsius_txt.grid(row=2, column=1, padx=10, pady=5)

    # Fahrenheit
    fahren_lbl = Label(winmain, font=("Arial", 12),
                       text="Fahrenheit:", bg='lightgrey')
    fahren_lbl.grid(row=3, column=0, sticky="e", padx=10, pady=5)

    fahren_txt = Entry(winmain, width=20, font=("Arial", 12))
    fahren_txt.grid(row=3, column=1, padx=10, pady=5)

    # Error message
    error_lbl = Label(winmain, font=("Arial", 10),
                      text="Error message:", bg='lightgrey')
    error_lbl.grid(row=4, column=0, sticky="e", padx=10, pady=10)

    error_txt = Entry(winmain, width=30, font=("Arial", 10),
                      state='readonly')
    error_txt.grid(row=4, column=1, columnspan=2, padx=10, pady=10)

    return kelvin_txt, celsius_txt, fahren_txt, error_txt


def btns(winmain, kelvin_txt, celsius_txt, fahren_txt, error_txt):
    """Create CALC, CLEAR, and optional QUIT buttons."""
    # CALC
    cmdcalc = Button(winmain,
                     font=("Arial Bold", 12),
                     text="CALC",
                     width=10,
                     command=lambda: calc_temps(kelvin_txt, celsius_txt,
                                                fahren_txt, error_txt))
    cmdcalc.grid(row=5, column=0, pady=10)

    # CLEAR
    cmdclear = Button(winmain,
                      font=("Arial Bold", 12),
                      text="CLEAR",
                      width=10,
                      command=lambda: clear_all(kelvin_txt, celsius_txt,
                                                fahren_txt, error_txt))
    cmdclear.grid(row=5, column=1, pady=10)

    # OPTIONAL: QUIT button at bottom (assignment says optional)
    cmdquit = Button(winmain,
                     font=("Arial Bold", 12),
                     text="QUIT",
                     width=8,
                     fg="red",
                     command=quit)
    cmdquit.grid(row=5, column=2, pady=10)

    return cmdcalc, cmdclear, cmdquit

# Main routine (like win001 in slides) 

def win001():
    (winmain, txt) = createwinmain()
    (kelvin_txt, celsius_txt,
     fahren_txt, error_txt) = labeltxts(winmain)
    (cmdcalc, cmdclear, cmdquit) = btns(winmain, kelvin_txt,
                                        celsius_txt, fahren_txt,
                                        error_txt)
    kelvin_txt.focus_set()
    mainloop()

win001()
