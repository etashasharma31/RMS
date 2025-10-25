import tkinter as tk
from tkinter import messagebox
from tkinter import *
from PIL import Image,ImageTk
import re
import os

# Function to validate username and password
def validate_login():
    username_input = username_entry.get()
    password_input = password_entry.get()

    # Check username and password
    if username_input == "admin" and re.match(r"^[A-Z][A-Za-z0-9]*\d+$", password_input) and password_input == "Aptech123":
        
        try:
            messagebox.showinfo("Login Successful", "Welcome, admin!")
            root.destroy()
            os.system("rms.py")
        except:
            messagebox.showerror("Login Failed")
        
    
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

# Create the main window
root = tk.Tk()
root.title("Login Page")
root.geometry("560x300")
root['bg']="lavender"

# Username label and entry
username_label = tk.Label(root, text="Username:",font=("monospace",15))
username_label.place(x=250, y=70)
username_entry = tk.Entry(root,font=("monospace",13))
username_entry.place(x=350, y=70)

# Password label and entry
password_label = tk.Label(root, text="Password:",font=("monospace",15))
password_label.place(x=250, y=120)
password_entry = tk.Entry(root, show="*",font=("monospace",13))
password_entry.place(x=350, y=120)

# Login button
login_button = tk.Button(root, text="Login", command=validate_login,font=("monospace",15))
login_button.place(x=380, y=160)

image=Image.open("download.jpg")

resize_image=image.resize((180,180))

img=ImageTk.PhotoImage(resize_image)

label1=Label(image=img)
label1.image=img
label1.place(x=60,y=20)

# Run the application
root.mainloop()
