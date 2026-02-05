from tkinter import *
#need to install on all machines
from tkmacosx import Button

def save_file():
    print("saved")
    text = t.get("1.0",END)
    with open('example.txt', 'w') as f:
       f.write(text)
    
def open_file():
    print("open")
    with open('example.txt', 'r') as f:
        content = f.read()
        print(content)
        t.delete("1.0", END)
        t.insert("1.0", content)

def close():
    root.destroy()


# Create the main window
root = Tk()
root.title("Note app")
#Set size of window
root.geometry("300x150")

# Create buttons
Save_button = Button(root, text="Save", background='white',command=save_file)
open_button = Button(root, text="Open", background='white',command=open_file)
Exit_button = Button(root, text="Exit", background='white',command=close)
t = Text(root, height = 10, width = 52)
#Add a label
label = Label(root, text="Notes")


# Place widgets in window (with pack function!)
label.grid(row=3, column=1)
Save_button.grid(row=6, column=0)
open_button.grid(row=6, column=1)
Exit_button.grid(row=6, column=2)
t.grid(row=5, column=1)



# Start the GUI event loop
root.mainloop()