import tkinter as tk
from tkinter import ttk,messagebox
import mysql.connector

def insert_data():
    a = entry_sno.get()
    b = entry_name.get()
    c = entry_course.get()
    d = age_num.get()

    if not (a and b and c and d):
        messagebox.showwarning("Input error","Please fill all the fields")
        return

    try:
        conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "",
            database = "dhaniya",
            charset = "utf8"
            )

        cursor = conn.cursor()
        str1 = " insert into tkinter_project values("+a+",'"+b+"','"+c+"','"+d+"')"
        cursor.execute(str1)

        conn.commit()
        messagebox.showinfo("success","details inserted successfully")

        entry_sno.delete(0 , tk.END)
        entry_name.delete(0 , tk.END)
        entry_course.delete(0 , tk.END)
        age_num.set("")

    except mysql.connector.Error as err:
        messagebox.showerror("Database error", f"Error : {err}")
            
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def fetch_data():
    a = entry_sno.get()

    if not a:
        messagebox.showwarning("please enter a valid serial no to search")
        return
    try:
        conn = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "",
        database = "dhaniya",
        charset = "utf8"
        )

        cursor = conn.cursor()
        sql = "SELECT * FROM tkinter_project WHERE sno = " + str(a)
        cursor.execute(sql)
        result = cursor.fetchone()

        if result:
            entry_name.delete(0, tk.END)
            entry_course.delete(0, tk.END)
            age_num.set("")

            entry_name.insert(0, result[1])
            entry_course.insert(0, result[2])
            age_num.set(result[3])
            messagebox.showinfo("Record Found" , f"S.No {a} fetched successfully!!")
            
        else:
            messagebox.showinfo("No record found", f"No record found for S.No {a}")
             
    except mysql.connector. Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

root = tk.Tk()
root.title("Details Form")
root.geometry("400x350")

tk.Label (root, text="Serial No:").place ( x = 30 , y = 20 )

entry_sno = tk.Entry(root)
entry_sno.place ( x = 150 , y = 20 )

tk.Label(root, text = "Name:").place (x = 30 , y = 60 )
entry_name = tk.Entry(root)
entry_name.place(x = 150 , y = 60)

tk.Label(root, text = "Course:").place (x = 30 , y = 100 )
entry_course = tk.Entry(root)
entry_course.place(x = 150 , y = 100)

tk.Label(root, text = "Age:").place (x = 30 , y = 140 )

age_num = tk.StringVar()

tk.Radiobutton(root , text = "18-" , variable = age_num , value = "18-").place(x = 150 , y = 180)
tk.Radiobutton(root , text = "18+" , variable = age_num , value = "18+").place(x = 210 , y = 180)

insert_button = tk.Button (root , text = "Insert" , command = insert_data)
insert_button.place(x = 100 , y = 250)

fetch_button = tk.Button(root , text = "Fetch Record" , command = fetch_data)
fetch_button.place(x = 200 , y = 250)

root.mainloop()
