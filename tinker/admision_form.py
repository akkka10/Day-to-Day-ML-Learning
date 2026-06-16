import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sqlite3

# Database setup
def setup_db():
    # Creating a new database to accommodate the new columns
    conn = sqlite3.connect('iintm_admissions_full.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS Admissions 
                      (ID INTEGER PRIMARY KEY AUTOINCREMENT, 
                       Name TEXT, 
                       Course TEXT,
                       Phone TEXT,
                       AltPhone TEXT,
                       Email TEXT,
                       Address TEXT)''')
    conn.commit()
    conn.close()

# Insert and Validation function
def submit_data():
    # Get all inputs and remove accidental spaces
    name = entry_name.get().strip()
    course = course_var.get()
    phone = entry_phone.get().strip()
    alt_phone = entry_alt_phone.get().strip()
    email = entry_email.get().strip()
    address = text_address.get("1.0", tk.END).strip() # For text boxes
    
    # --- VALIDITY CHECKS ---
    
    # 1. Check for empty mandatory fields
    if not name or course == "Select Course" or not phone or not email or not address:
        messagebox.showwarning("Validation Error", "Name, Course, Phone, Email, and Address are required fields.")
        return
        
    # 2. Check if primary phone is exactly 10 digits
    if not (phone.isdigit() and len(phone) == 10):
        messagebox.showwarning("Validation Error", "Primary Phone Number must be exactly 10 digits.")
        return
        
    # 3. Check alt phone ONLY if they typed something in
    if alt_phone != "":
        if not (alt_phone.isdigit() and len(alt_phone) == 10):
            messagebox.showwarning("Validation Error", "Alternate Phone Number must be exactly 10 digits.")
            return
            
    # 4. Basic Email Validation (must contain @ and .)
    if "@" not in email or "." not in email:
        messagebox.showwarning("Validation Error", "Please enter a valid email address.")
        return

    # --- DATABASE INSERTION ---
    try:
        conn = sqlite3.connect('iintm_admissions_full.db')
        cursor = conn.cursor()
        
        cursor.execute('''INSERT INTO Admissions 
                          (Name, Course, Phone, AltPhone, Email, Address) 
                          VALUES (?, ?, ?, ?, ?, ?)''', 
                          (name, course, phone, alt_phone, email, address))
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Success", f"Application for {name} submitted successfully!")
        
        # Clear the form
        entry_name.delete(0, tk.END)
        course_var.set("Select Course")
        entry_phone.delete(0, tk.END)
        entry_alt_phone.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        text_address.delete("1.0", tk.END)
        
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

# Initialize Database
setup_db()

# --- GUI Setup ---
root = tk.Tk()
root.title("IINTM Janakpuri - Comprehensive Admission Portal")
root.geometry("400x550") # Taller window for new fields

tk.Label(root, text="IINTM Application Form", font=("Helvetica", 14, "bold")).pack(pady=10)

# Name
tk.Label(root, text="Student Name *").pack()
entry_name = tk.Entry(root, width=35)
entry_name.pack(pady=2)

# Course
tk.Label(root, text="Select Course *").pack()
course_var = tk.StringVar()
course_var.set("Select Course")
dropdown = ttk.OptionMenu(root, course_var, "Select Course", "BCA", "BBA", "BCOM")
dropdown.pack(pady=2)

# Phone Number
tk.Label(root, text="Phone Number *").pack()
entry_phone = tk.Entry(root, width=35)
entry_phone.pack(pady=2)

# Alternate Phone Number
tk.Label(root, text="Alternate Phone Number").pack()
entry_alt_phone = tk.Entry(root, width=35)
entry_alt_phone.pack(pady=2)

# Email
tk.Label(root, text="Email Address *").pack()
entry_email = tk.Entry(root, width=35)
entry_email.pack(pady=2)

# Address (Using a Text widget instead of Entry for multiple lines)
tk.Label(root, text="Home Address *").pack()
text_address = tk.Text(root, width=30, height=4) 
text_address.pack(pady=2)

# Submit Button
submit_btn = tk.Button(root, text="Submit Application", command=submit_data, bg="#004080", fg="white", width=20)
submit_btn.pack(pady=20)

root.mainloop()