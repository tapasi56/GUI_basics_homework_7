from tkinter import *

base = Tk()

base.geometry("300x300")

base.title("Book inventory")

book_title= Label(base, text= "Book Title ").place(x=40, y=20)

book_title_box = Entry(base, width= 15, bd= 5 ).place(x=140, y=20)

author_name= Label(base, text= "Author name ").place(x=40, y=70)

author_name_box = Entry(base, width= 15, bd= 5 ).place(x=140, y=70)

price= Label(base, text= "Price ").place(x=80, y=120)

price_box = Entry(base, width= 15, bd= 5 ).place(x=140, y=120)

btn = Button(base, text = 'Save book', bd = '5')

btn.pack(side='bottom')

base.mainloop()





