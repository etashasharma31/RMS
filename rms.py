from tkinter import *
import os

def place_order():
    parent.destroy()
    os.system('menu.py')

def view_details():
    os.system('reg_data.txt')

def contact_us():
    os.system('contact_us.py')
parent = Tk()
parent.title("Restaurant Management System")
parent.geometry("1000x1000")
parent['bg'] = "darkgrey"
lb = Label(parent, text="RESTAURANT MANAGEMENT SYSTEM", font=("algerian", 40, "bold"), bg="lightgrey", fg="green", width="60")
lb.place(x=-410, y=20)
lb = Label(parent, text="Welcome to our Restaurant", font=("algerian", 20), fg="green", bg="lightgrey", width="90")
lb.place(x=0, y=80)

bt1 = Button(parent, text="Place Order", command=place_order, font=("algerian", 30), bg="white", width="13")
bt1.place(x=440, y=150)
bt2 = Button(parent, text="View Details", command=view_details, font=("algerian", 30), bg="white", width="13")
bt2.place(x=440, y=300)
bt3 = Button(parent, text="Contact Us", command=contact_us, font=("algerian", 30), bg="red", width="13")
bt3.place(x=440, y=450)

parent.mainloop()
