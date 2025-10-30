import random
import tkinter as tk
from tkinter import messagebox

class JokeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Alexa Joke Teller")
        self.root.geometry("500x300")
        self.root.configure(bg='#2C3E50')  # For the Dark blue background
        
        self.jokes = self.load_jokes("C:/Users/blessed/Downloads/randomJokes.txt")
        
        self.create_widgets()
    
    def load_jokes(self, filename):
        try:
            with open(filename, 'r') as file:
                return [line.strip() for line in file if '?' in line]
        except FileNotFoundError:
            messagebox.showerror("Error", "Joke file not found!")
            return []
    
    def create_widgets(self):
        # For the Title
        title_label = tk.Label(self.root, text="Alexa Joke Teller", 
                              font=("Arial", 18, "bold"), 
                              bg='#2C3E50', fg='#ECF0F1')
        title_label.pack(pady=20)
        
        # Setup for the label
        self.setup_label = tk.Label(self.root, text="", 
                                   font=("Arial", 12), 
                                   bg='#34495E', fg='#BDC3C7',
                                   wraplength=400, padx=10, pady=10)
        self.setup_label.pack(pady=10, fill='x', padx=20)
        
        # Setup for the Punchline label
        self.punchline_label = tk.Label(self.root, text="", 
                                       font=("Arial", 12, "bold"), 
                                       bg='#34495E', fg='#F39C12',
                                       wraplength=400, padx=10, pady=10)
        self.punchline_label.pack(pady=10, fill='x', padx=20)
        
        # for the Buttons
        button_frame = tk.Frame(self.root, bg='#2C3E50')
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Tell me a joke!", 
                 command=self.tell_joke, 
                 font=("Arial", 10, "bold"),
                 bg='#3498DB', fg='white',
                 width=15, height=2).pack(side='left', padx=10)
        
        tk.Button(button_frame, text="Quit", 
                 command=self.root.quit,
                 font=("Arial", 10, "bold"),
                 bg='#E74C3C', fg='white',
                 width=15, height=2).pack(side='left', padx=10)
    
    def tell_joke(self):
        if not self.jokes:
            messagebox.showerror("Error", "No jokes available!")
            return
        
        joke = random.choice(self.jokes)
        setup, punchline = joke.split('?', 1)
        
        self.setup_label.config(text=setup + '?')
        self.punchline_label.config(text="")
        
        self.root.after(2000, lambda: self.show_punchline(punchline.strip()))
    
    def show_punchline(self, punchline):
        self.punchline_label.config(text=punchline)

if __name__ == "__main__":
    root = tk.Tk()
    app = JokeApp(root)
    root.mainloop()