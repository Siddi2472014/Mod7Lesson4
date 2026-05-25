from tkinter import *
import tkinter.filedialog as tkDialog
window=Tk()
window.title("Text Editor")
window.geometry("500x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)
frame=Frame(window, bg="lightblue", relief=RAISED, bd=2)
frame.grid(row=0, column=0, sticky="nsew")
text=Text(window)
text.grid(row=0, column=1, sticky="nsew")
b1=Button(frame, text="Open")
b1.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
b2=Button(frame, text="Save as...")
b2.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
def open():
    file=tkDialog.askopenfile(parent=window, mode='rb', title='Choose a file')
    if file!=None:
        contents=file.read()
        text.insert('1.0', contents)
        file.close()
def save():
    file=tkDialog.asksaveasfile(defaultextension='.txt', mode='w', title='Save file as', filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if file!=None:
        data=text.get('1.0', END+'-1c')
        file.write(data)
        file.close()
b1.config(command=open)
b2.config(command=save)

window.mainloop()