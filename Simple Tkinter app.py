from tkinter import *
#need to install on all machines
from tkmacosx import Button

# Create the main window
root = Tk()
root.title("SImple tkinter app")

#Set size of window
root.geometry("300x150")
with open("demofile.txt", "w") as f:
  f.write("Woops! I have deleted the content!")

#open and read the file after the overwriting:
with open("demofile.txt") as f:
  print(f.read())

  text = textbox.get("1.0", tk.END)
  print("Youn entered:")
  print(text)
#def write():
	#root.title(t.get("1.0",END))
#def write():
	#root.title(t.get("1.0",END))
# Create buttons
write_button = Button(root, text="Write To File", background='white',command=write)
#read_button = Button(root, text="Read From File", background='white',command=read)
t = Textbox(root, height = 10, width = 52)
#Add a label


# Place widgets in window (with pack function!)

write_button.grid(row=2, column=1)
#read_button.grid(row=3, column=1)
t.grid(row=1, column=1)



# Start the GUI event loop
root.mainloop()