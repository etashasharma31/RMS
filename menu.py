from tkinter import *
from tkinter import messagebox
import os


def place_order():
    customer_name = name_entry.get()
    customer_mobile = mobile_entry.get()
    customer_email = email_entry.get()
    food_item = food_item_entry.get()

    if customer_name and customer_mobile and customer_email and food_item:
        messagebox.showinfo("Order Placed", f"Order for {food_item} has been placed successfully!\nCustomer Details:\nName: {customer_name}\nMobile: {customer_mobile}\nEmail: {customer_email}")
        reg={}
        f=open('reg_data.txt','w')
        reg["Fname"]=name_entry.get()
        reg["Fmobile"]=mobile_entry.get()
        reg["Femail"]=email_entry.get()
        reg["Ffood-itmes"]=food_item_entry.get()
        f.write(str(reg))
        f.close()
        messagebox.showinfo("Success", "Registration Successfully")
        main.destroy()
        os.system('login.py')
    return

main = Tk()
main.title("Restaurant Management System")
main.geometry("400x300")
main['bg']="lavender"


title_label = Label(main, text="Place Your Order", font=("Algerian", 16),bg="lightgrey")
title_label.place(x=120, y=20)


name_label = Label(main, text="Customer Name:", font=("Algerian", 12),bg="lightgrey")
name_label.place(x=30, y=70)
name_entry = Entry(main, font=("Arial", 12))
name_entry.place(x=170, y=70)


mobile_label = Label(main, text="Mobile Number:", font=("Algerian", 12),bg="lightgrey")
mobile_label.place(x=30, y=110)
mobile_entry = Entry(main, font=("Arial", 12))
mobile_entry.place(x=170, y=110)


email_label = Label(main, text="Email Address:", font=("Algerian", 12),bg="lightgrey")
email_label.place(x=30, y=150)
email_entry = Entry(main, font=("Arial", 12))
email_entry.place(x=170, y=150)


food_item_label = Label(main, text="Food Item:", font=("Algerian", 12),bg="lightgrey")
food_item_label.place(x=30, y=190)
food_item_entry =Entry(main, font=("Arial", 12))
food_item_entry.place(x=170, y=190)


place_button = Button(main, text="Place Order", font=("Arial", 12), command=place_order)
place_button.place(x=150, y=230)


main.mainloop()
