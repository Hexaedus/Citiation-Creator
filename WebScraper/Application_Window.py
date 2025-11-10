import tkinter
from tkinter import *
from tkinter import ttk

class AppWindow(Tk):
    def __init__(self):
        super().__init__()
        self.title("Pokedex")
        self.geometry("600x400")

        # Sprite Frame
        ttk.Frame(self, borderwidth=5, relief="sunken", width=150, height=150).grid(column=0, row=0, rowspan=2)
        # Poke name/ index no.
        Text(self, borderwidth=3, relief="sunken", width=36, height=2).grid(column=1, row=0, columnspan=3)
        # Footprint
        ttk.Frame(self, borderwidth=3, relief="sunken", width=80, height=80).grid(column=1, row=1)
        # Type 1
        ttk.Frame(self, borderwidth=1, relief="sunken", width=70, height=22 ).grid(column=2, row=1)
        # Type 2
        ttk.Frame(self, borderwidth=1, relief="sunken", width=70, height=22).grid(column=3, row=1)
        # Height + Weight
        # Description
        Text(self, borderwidth=5, relief="solid", width= 60, height= 10).grid(column=0, row=4, columnspan=4)
