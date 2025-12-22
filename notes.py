from tkinter import *
#need to install on all machines
from tkmacosx import Button

# Create the main window
root = Tk()
root.title("Note app")

#Set size of window
root.geometry("300x150")

# Create buttons
light_button = Button(root, text="Save", background='white')
t = Text(root, height = 10, width = 52)
#Add a label
label = Label(root, text="Notes")

# Place widgets in window (with pack function!)
label.grid(row=3, column=1)
light_button.grid(row=5, column=0)
t.grid(row=5, column=1)



# Start the GUI event loop
root.mainloop()