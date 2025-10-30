import tkinter as tk
from tkinter import ttk, messagebox
import os

class StudentManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Manager")
        self.root.geometry("700x500")
        
        # The file path for student data
        self.file_path = r"C:\Users\blessed\Downloads\studentMarks.txt"
        # To Load student data from file
        self.students = self.load_students()
        # For Creating the main menu interface
        self.create_main_menu()
    
    def load_students(self):
        # To Check if data file exists
        if not os.path.exists(self.file_path):
            messagebox.showerror("Error", "Student data file not found")
            return []
        try:
            # For Read file and skip first line (count)
            with open(self.file_path, 'r') as file:
                lines = file.readlines()[1:]
            students = []
            # To Parse each student in the record
            for line in lines:
                data = line.strip().split(',')
                if len(data) >= 6:
                    students.append({
                        'code': data[0], 'name': data[1],
                        'course1': int(data[2]), 'course2': int(data[3]),
                        'course3': int(data[4]), 'exam': int(data[5])
                    })
            return students
        except Exception as e:
            messagebox.showerror("Error", f"Error loading data: {e}")
            return []
    
    def calculate_percentage(self, student):
        # To Calculate the total percentage from coursework and exam
        coursework = student['course1'] + student['course2'] + student['course3']
        return ((coursework + student['exam']) / 160) * 100
    
    def get_grade(self, percentage):
        # For Converting the percentage to letter grade
        if percentage >= 70: return 'A'
        if percentage >= 60: return 'B'
        if percentage >= 50: return 'C'
        if percentage >= 40: return 'D'
        return 'F'
    
    def create_main_menu(self):
        # To clear screen and create the main menu
        self.clear_screen()
        tk.Label(self.root, text="🎓 Student Management System", 
                font=('Arial', 16, 'bold'), fg='#2c3e50').pack(pady=20)
        
        # For the main menu buttons
        buttons = [
            ("📊 View All Students", self.view_all),
            ("👤 View Individual Student", self.view_individual),
            ("🏆 Highest Scoring Student", lambda: self.show_extreme(True)),
            ("📉 Lowest Scoring Student", lambda: self.show_extreme(False))
        ]
        
        # For Creating the buttons and for each menu option
        for text, command in buttons:
            tk.Button(self.root, text=text, command=command, 
                     font=('Arial', 12), width=25, bg='#3498db', fg='white'
                     ).pack(pady=8)
        
        # To display the statistics if students exist
        if self.students:
            avg = sum(self.calculate_percentage(s) for s in self.students) / len(self.students)
            stats = f"Students: {len(self.students)} | Average: {avg:.1f}%"
            tk.Label(self.root, text=stats, font=('Arial', 10), fg='#7f8c8d'
                    ).pack(side='bottom', pady=10)
    
    def view_all(self):
        # To display all the students in scrollable view
        self.clear_screen()
        self.create_back_button(self.create_main_menu)
        
        if not self.students:
            messagebox.showinfo("Info", "No student records")
            return
        
        # To create the scrollable frame
        frame = tk.Frame(self.root)
        frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        canvas = tk.Canvas(frame)
        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
        scrollable = tk.Frame(canvas)
        
        scrollable.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # To display each student as a card
        for student in self.students:
            self.display_student_card(scrollable, student)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def view_individual(self):
        # For showing individual student selection screen
        self.clear_screen()
        self.create_back_button(self.create_main_menu)
        
        if not self.students:
            messagebox.showinfo("Info", "No student records")
            return
        
        tk.Label(self.root, text="👥 Select Student:", font=('Arial', 12)
                ).pack(pady=10)
        
        # To create button for each student
        for student in self.students:
            btn = tk.Button(self.root, 
                          text=f"🎓 {student['name']} ({student['code']})",
                          command=lambda s=student: self.show_student_details(s),
                          font=('Arial', 10), width=30)
            btn.pack(pady=3)
    
    def show_student_details(self, student):
        # To display the detailed view for a single student
        self.clear_screen()
        self.create_back_button(self.view_individual)
        
        # To calculate the student performance metrics
        perc = self.calculate_percentage(student)
        grade = self.get_grade(perc)
        coursework = student['course1'] + student['course2'] + student['course3']
        
        # The student detail fields
        details = [
            ("👤 Name", student['name']),
            ("🆔 Student Code", student['code']),
            ("📚 Coursework", f"{coursework}/60"),
            ("📝 Exam", f"{student['exam']}/100"),
            ("📊 Overall", f"{perc:.1f}%"),
            ("🎓 Grade", grade)
        ]
        
        # For displaying each detail in a row
        for label, value in details:
            row = tk.Frame(self.root)
            row.pack(fill='x', padx=50, pady=8)
            tk.Label(row, text=label, font=('Arial', 11, 'bold'), 
                    width=15, anchor='w').pack(side='left')
            tk.Label(row, text=value, font=('Arial', 11)).pack(side='left')
    
    def show_extreme(self, highest):
        # To show highest or lowest scoring student
        if not self.students:
            messagebox.showinfo("Info", "No student records")
            return
        #For finding student with max or min percentage
        student = max(self.students, key=self.calculate_percentage) if highest else min(self.students, key=self.calculate_percentage)
        self.show_student_details(student)
    
    def display_student_card(self, parent, student):
        # to create a card display for a student
        frame = tk.LabelFrame(parent, text=f"🎓 {student['name']}", font=('Arial', 10, 'bold'))
        frame.pack(fill='x', pady=5, padx=10)
        
        # for calculating the performance metrics
        perc = self.calculate_percentage(student)
        grade = self.get_grade(perc)
        coursework = student['course1'] + student['course2'] + student['course3']
        
        # to display the student information
        info = f"🆔 Code: {student['code']} | 📚 Coursework: {coursework}/60 | 📝 Exam: {student['exam']}/100"
        tk.Label(frame, text=info, font=('Arial', 9)).pack(anchor='w')
        tk.Label(frame, text=f"📊 Overall: {perc:.1f}% | 🎓 Grade: {grade}", 
                font=('Arial', 9, 'bold'), fg='#2c3e50').pack(anchor='w')
    
    def create_back_button(self, command):
        # Creating the nav back button
        tk.Button(self.root, text="⬅️ Back", command=command,
                 font=('Arial', 10), bg='#95a5a6', fg='white'
                 ).pack(anchor='nw', padx=10, pady=10)
    
    def clear_screen(self):
        # To remove all the widgets from screen
        for widget in self.root.winfo_children():
            widget.destroy()

# To start the program
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManager(root)
    root.mainloop()