import sqlite3

def view_records():
    try:
        # Connect to your specific database
        conn = sqlite3.connect('iintm_admissions_full.db')
        cursor = conn.cursor()
        
        # Select all columns from the Admissions table
        cursor.execute("SELECT * FROM Admissions")
        records = cursor.fetchall()
        
        if not records:
            print("The database is currently empty.")
        else:
            print("--- IINTM Admission Records ---")
            for row in records:
                print(f"ID: {row[0]}")
                print(f"Name: {row[1]} | Course: {row[2]}")
                print(f"Phone: {row[3]} | Alt: {row[4]}")
                print(f"Email: {row[5]}")
                print(f"Address: {row[6].strip()}")
                print("-" * 30)
                
        conn.close()
    except Exception as e:
        print("Error reading database:", e)

# Run the function
view_records()