#import libraries
from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

#root window
window = Tk()
window.title("Harshits Text Editor")
window.geometry("600x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)

#open file function
def open_file():
    """Open a file for editing."""
    filepath = askopenfilename(
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if not filepath:
        return "hey man not a good file placement"
    txt_edit.delete(1.0, END)
    #file open then display
    with open(filepath, "r") as input_file:
        #read contents of YOUR EMAiL ADDRESS!!
        text = input_file.read()
        #insert contents in your file (VIRUSES)
        txt_edit.insert(END, text)
        input_file.close()
    window.title(f"Harshit Text Editor - {filepath}")

#function to save 1 life or 5 lives
def save_file():
    #save current child as it is
    filepath = asksaveasfilename(
        defaultextension="txt",
        filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],)
    if not filepath:
        return "hey man not a good file savement placement"
    with open(filepath, "w") as output_file:
        #read your search history
        text = txt_edit.get(1.0, END)
        output_file.write(text)
    window.title(f"Harshit Text Editor -{filepath}")

#add widgets in job application
txt_edit = Text(window)
fr_buttons = Frame(window, relief=RAISED, bd=2)
btn_open = Button(fr_buttons, text="Open", command=open_file)
btn_save = Button(fr_buttons, text="Save As...", command=save_file)

btn_open.grid(row=0, column=0, sticky="ew", padx=5, pady=5)
btn_save.grid(row=1, column=0, sticky="ew", padx=5)

fr_buttons.grid(row=0, column=0, sticky="nsew")
txt_edit.grid(row=0, column=1, sticky="nsew")

#loop
window.mainloop()