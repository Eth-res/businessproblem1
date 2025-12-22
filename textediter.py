from tkinter import *
#need to install on all machines
from tkmacosx import Button

# Create the main window
root = Tk()
root.title("Stop Light")

#Set size of window
root.geometry("300x150")

# Create buttons
red_button = Button(root, text="Red", background='red')
yellow_button = Button(root, text="Yellow", background='yellow')
green_button = Button(root, text="Green", background='Green')
light_button = Button(root, text="Color of LIGHT", background='white')
t = Text(root, height = 10, width = 52)
#Add a label
label = Label(root, text="what color is the light?!")

# Place widgets in window (with pack function!)
label.grid(row=3, column=1)
red_button.grid(row=1, column=1)
yellow_button.grid(row=1, column=2)
green_button.grid(row=1, column=0)
light_button.grid(row=5, column=0)
t.grid(row=5, column=1)
# green_button.


# Start the GUI event loop
root.mainloop()