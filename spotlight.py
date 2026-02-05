from tkinter import *
#need to install on all machines
from tkmacosx import Button

# Create the main window
root = Tk()
root.title("Enter Title Here")

#Set size of window
root.geometry("300x150")

# Create buttons
red_button = Button(root, text="Red", background='red')
yellow_button = Button(root, text="Yellow", background='yellow',padx=20)
green_button = Button(root, text="Green", background='Green',padx=10)
t = Text(root, height = 10, width = 52)
#Add a label
label = Label(root, text="This is a spotlight")

# Place widgets in window (with pack function!)
label.pack()
red_button.pack()
yellow_button.pack()
green_button.pack()
t.pack()
# green_button.


# Start the GUI event loop
root.mainloop()