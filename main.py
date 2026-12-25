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
window.geometry("360x340")
window.configure(bg="#f4f6f8")

style = ttk.Style()
style.theme_use("clam")
style.configure("TFrame", background="white")
style.configure("TLabel", background="white", font=("Segoe UI", 11))
style.configure("Title.TLabel", font=("Segoe UI", 16, "bold"))
style.configure("Total.TLabel", font=("Segoe UI", 14, "bold"), foreground="#16a34a")
style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=8,
                background="#2563eb", foreground="white")
style.map("TButton", background=[("active", "#1d4ed8")])

card = ttk.Frame(window, padding=24)
card.pack(expand=True, fill="both", padx=16, pady=16)

ttk.Label(card, text="Vehicle Rental", style="Title.TLabel").pack(pady=(0, 16))

ttk.Label(card, text="Vehicle").pack(anchor="w")
choice = ttk.Combobox(card, values=list(vehicles), state="readonly")
choice.current(0)
choice.pack(fill="x", pady=(4, 12))

ttk.Label(card, text="Days").pack(anchor="w")
days_entry = ttk.Entry(card)
days_entry.pack(fill="x", pady=(4, 16))

ttk.Button(card, text="Calculate", command=calculate).pack(fill="x")
result = ttk.Label(card, text="", style="Total.TLabel")
result.pack(pady=(16, 0))

window.mainloop()