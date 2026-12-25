import tkinter as tk
from tkinter import ttk, messagebox
from abc import ABC, abstractmethod

class Vehicle(ABC):                      # abstraction
    def __init__(self, name, price):
        self.name = name
        self.__price = price             # encapsulation

    @property
    def price(self):
        return self.__price

    @abstractmethod
    def cost(self, days):
        pass

class Car(Vehicle):                      # inheritance
    def cost(self, days):
        return self.price * days

class Motorbike(Vehicle):
    def cost(self, days):                # polymorphism
        total = self.price * days
        return total * 0.9 if days >= 3 else total

vehicles = {
    "Dacia Logan": Car("Dacia Logan", 300),
    "Yamaha": Motorbike("Yamaha", 150),
}

def calculate():
    try:
        days = int(days_entry.get())
        if days < 1:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter a whole number of days (1 or more).")
        return
    total = vehicles[choice.get()].cost(days)
    result.config(text=f"Total: {total:.2f} DH")

window = tk.Tk()
window.title("Vehicle Rental")
window.geometry("300x220")

tk.Label(window, text="Vehicle").pack(pady=5)
choice = ttk.Combobox(window, values=list(vehicles), state="readonly")
choice.current(0)
choice.pack()

tk.Label(window, text="Days").pack(pady=5)
days_entry = tk.Entry(window)
days_entry.pack()

tk.Button(window, text="Calculate", command=calculate).pack(pady=10)
result = tk.Label(window, text="")
result.pack()

window.mainloop()