import random
import tkinter as tk
from tkinter import messagebox

class MathQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title("Math Quiz")
        
        # For the somehwat modern font settings to have better appearance
        self.title_font = ("Segoe UI", 16, "bold")
        self.header_font = ("Segoe UI", 14)
        self.normal_font = ("Segoe UI", 12)
        self.question_font = ("Segoe UI", 18, "bold")
        
        # To initialize the game variables
        self.difficulty = 1
        self.score = 0
        self.current_question = 0
        self.total_questions = 10
        
        # Starting the main menu
        self.create_menu()
    
    def create_menu(self):
        """Create the main menu with difficulty options"""
        self.clear_screen()
        
        # For displaying the title and difficulty of the buttons
        tk.Label(self.root, text="DIFFICULTY LEVEL", font=self.title_font).pack(pady=15)
        tk.Button(self.root, text="1. Easy", command=lambda: self.start_game(1), 
                 font=self.normal_font, width=15).pack(pady=8)
        tk.Button(self.root, text="2. Moderate", command=lambda: self.start_game(2), 
                 font=self.normal_font, width=15).pack(pady=8)
        tk.Button(self.root, text="3. Advanced", command=lambda: self.start_game(3), 
                 font=self.normal_font, width=15).pack(pady=8)
    
    def start_game(self, difficulty):
        """Start a new game with selected difficulty"""
        self.difficulty = difficulty
        self.score = 0
        self.current_question = 0
        self.ask_question()
    
    def random_int(self, difficulty):
        """Generate random numbers based on difficulty level"""
        if difficulty == 1:
            return random.randint(0, 9)        # Easy meaning single digits
        elif difficulty == 2:
            return random.randint(10, 99)      # Moderate: has two digits
        else:
            return random.randint(1000, 9999)  # Advanced: last has four digits
    
    def decide_operation(self):
        """Randomly choose between addition and subtraction"""
        return random.choice(['+', '-'])
    
    def ask_question(self):
        """Display the current question"""
        self.clear_screen()
        
        # for Checking if the quiz is complete
        if self.current_question >= self.total_questions:
            self.show_results()
            return
        
        # To generate th equestion numbers and operation
        self.num1 = self.random_int(self.difficulty)
        self.num2 = self.random_int(self.difficulty)
        self.operation = self.decide_operation()
        
        # To make sure subtraction gives the positive result
        if self.operation == '-' and self.num1 < self.num2:
            self.num1, self.num2 = self.num2, self.num1
        
        # For displaying the question header and score
        tk.Label(self.root, text=f"Question {self.current_question + 1}/{self.total_questions}", 
                font=self.header_font).pack(pady=8)
        tk.Label(self.root, text=f"Score: {self.score}", font=self.header_font).pack(pady=8)
        
        # For displaying the math question
        tk.Label(self.root, text=f"{self.num1} {self.operation} {self.num2} = ?", 
                font=self.question_font).pack(pady=25)
        
        # To answer the input field
        self.answer_entry = tk.Entry(self.root, font=self.question_font, width=10, justify='center')
        self.answer_entry.pack(pady=15)
        self.answer_entry.focus()
        self.answer_entry.bind('<Return>', lambda e: self.check_answer())
        
        # To submit the button
        tk.Button(self.root, text="Submit", command=self.check_answer, 
                 font=self.normal_font, width=10).pack(pady=10)
    
    def check_answer(self):
        """Check if user's answer is correct"""
        try:
            user_answer = int(self.answer_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a number")
            return
        
        # For calculating correct answer
        if self.operation == '+':
            correct = self.num1 + self.num2
        else:
            correct = self.num1 - self.num2
        
        # To Check the answer and the update score
        if user_answer == correct:
            self.score += 10
            messagebox.showinfo("Result", "Correct! 🎉")
        else:
            messagebox.showinfo("Result", f"Incorrect\nThe answer was {correct}")
        
        # For moving the next question
        self.current_question += 1
        self.ask_question()
    
    def show_results(self):
        """Display final results and grade"""
        self.clear_screen()
        
        # To show th ecompletion message and score
        tk.Label(self.root, text="QUIZ COMPLETE!", font=self.title_font).pack(pady=25)
        tk.Label(self.root, text=f"Final score: {self.score}/100", font=self.header_font).pack(pady=12)
        
        # For Calculation of the grade based on score
        if self.score >= 90:
            grade = "A+"
        elif self.score >= 80:
            grade = "A"
        elif self.score >= 70:
            grade = "B"
        elif self.score >= 60:
            grade = "C"
        elif self.score >= 50:
            grade = "D"
        else:
            grade = "F"
        
        # To Display the grade and nav buttons
        tk.Label(self.root, text=f"Grade: {grade}", font=self.header_font).pack(pady=12)
        
        tk.Button(self.root, text="Play Again", command=self.create_menu, 
                 font=self.normal_font, width=15).pack(pady=12)
        tk.Button(self.root, text="Exit", command=self.root.quit, 
                 font=self.normal_font, width=15).pack(pady=8)
    
    def clear_screen(self):
        """Remove all widgets from the screen"""
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    # For starting the application
    root = tk.Tk()
    app = MathQuiz(root)
    root.mainloop()