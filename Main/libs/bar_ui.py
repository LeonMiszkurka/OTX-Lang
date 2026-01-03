import tkinter as tk

class BarUI:
    def __init__(self):
        self.root = None
        self.buttons = {}

    def create_app(self, title, w, h):
        self.root = tk.Tk()
        self.root.title(title)
        self.root.geometry(f"{w}x{h}")

    def add_button(self, btn_id, text, action):
        btn = tk.Button(self.root, text=text, command=action)
        btn.pack(pady=10)
        self.buttons[btn_id] = btn

    def show(self):
        self.root.mainloop()
