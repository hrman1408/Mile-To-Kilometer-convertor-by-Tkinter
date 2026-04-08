from tkinter import *

#-------- Connectivity ---------
def convertor():
    do = float(entry.get())
    miles = do * 1.609
    label2.config(text=miles)

#-------- Set Window ---------
window = Tk()
window.title("Python program")
window.geometry("300x150")
window.config(padx=10, pady=20)

entry = Entry(width= 15, font=("Times New Roman",12 , "bold"))
entry.focus()
entry.grid(row=1, column=1)

label = Label(text="Miles", fg="black" , font=("Times New Roman",12 , "bold"))
label.grid(row=1, column=2)
label.config(padx=10, pady=5)

label1 = Label(text="is equal to", fg="black" , font=("Times New Roman",12 , "bold"))
label1.grid(row=2, column=0)

label2 = Label(text="0", fg="black" , font=("Times New Roman",12 , "bold"))
label2.grid(row=2, column=1)

label3 = Label(text="Km", fg="black" , font=("Times New Roman",12 , "bold"))
label3.grid(row=2, column=2)

button = Button(text="Convert", fg="black", font=("Times New Roman",10, "bold"), command=convertor)
button.grid(row=3, column=1)

window.mainloop()


