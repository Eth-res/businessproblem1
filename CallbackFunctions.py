from tkinter import *
#need to install on all machines
from tkmacosx import Button

def changeText():
	root.title(T.get("1.0", END))

# Create the main window
root = Tk()
root.title("Updating Labels")

#Set size of window
root.geometry("300x150")

# Create buttons
button_1 = Button(root, text="Button 1!", background='white')
button_2 = Button(root, text="Button 2!", background='white')
button_3 = Button(root, text="Button 3!", background='white')
Randombutton = Button(root, text="Randombutton", background='white')
#Add a label
label_1 = Label(root, text="Label 1")
label_2 = Label(root, text="Label 2")
label_3 = Label(root, text="Label 3")

# Place widgets in window (with pack function!)
label_1.grid(row=1, column=2)
label_2.grid(row=2, column=2)
label_3.grid(row=3, column=2)

button_1.grid(row=1, column=0)
button_2.grid(row=2, column=0)
button_3.grid(row=3, column=0)
Randombutton.grid(row=5, column=1)
# green_button.


# Start the GUI event loop
root.mainloop()