from tkinter import *
#need to install on all machines
from tkmacosx import Button

def changeTitle():
	root.title(T.get("1.0", END))

root = Tk()
root.title("Enter Title Here")

red_button = Button(root, text="Change Title!", command=changeTitle)
T = Text(root, height = 5, width = 52)
a
label = grid(root, text="ChangeTitle")
red_button.grid(row=1, column=1)
T.pack()
label.pack()

root.mainloop()