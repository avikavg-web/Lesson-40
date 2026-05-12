from tkinter import *

root = Tk()
root.title("Login App")
root.geometry("400x400")

frame = Frame(master = root, height = 200, width = 360, bg = "pink")

label1 = Label(frame, text = "Full Name", bg = "green", fg = "white", width = 10)
label2 = Label(frame, text = "Email ID", bg = "green", fg = "white", width = 10)
label3 = Label(frame, text = "Enter Password", bg = "green", fg = "white", width = 10)

name_entry = Entry(frame)
email_entry = Entry(frame)
pass_entry = Entry(frame, show = "*")

def display():
    name = name_entry.get()
    greet = "Hey" +name
    message = "New Account"
    textbox.insert(END, greet)
    textbox.insert(END, message)

textbox = Text(bg = "purple", fg = "black")

btn = Button(text = "Create Account", command = display, bg = "red")

frame.place(x = 20, y = 0)
label1.place(x = 20, y = 20)
name_entry.place(x = 150, y = 20)
label2.place(x = 20, y = 80)
email_entry.place(x = 150, y = 80)
label3.place(x = 20, y = 140)
pass_entry.place(x = 150, y = 140)
btn.place(x = 130, y = 210)
textbox.place(y = 250)
root.mainloop()