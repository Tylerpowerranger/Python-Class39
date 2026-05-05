from tkinter import *

# import only asksaveasfile from filedialog
# which is used to save file in any extension
from tkinter.filedialog import asksaveasfile,askopenfilename

root = Tk()
root.geometry('600x500')
root.config(bg="blue")
my_frame = Frame(root, bg="red")
my_frame.pack(pady=10)
# function to call when user press
# the save button, a filedialog will
# open and ask to save file
def open():
    filename = askopenfilename(filetypes=[('All Files', '.*'), ('Python Files', '*.py'), ('Text Document', '*.txt')])

    if filename:

        with open(filename, 'r') as file:

            text1.delete('1.0', END) # Clear existing text

            text1.insert('1.0', file.read()) # Load file content into text area
def save():
    files = [('All Files', '.*'),
    ('Python Files', '*.py'),
    ('Text Document', '*.txt')]
    file = asksaveasfile(filetypes = files, defaultextension = '.txt')
    if file:


        file.write(text1.get('1.0', END))

        file.close()
# Create an outer frame for the border effect
border_frame = Frame(root, bg="white", borderwidth=5, relief="solid") 
border_frame.pack(pady=10) 
btn1=Button(border_frame,text='open',command=open,padx=25,pady=5)
btn1.pack(padx=5,pady=2)
btn = Button(border_frame, text = 'Save', command = lambda : save(),padx=25,pady=2)
btn.pack(side = TOP,padx=5,pady=4)
text1=Text(my_frame,width=60,height=50,wrap=WORD)
text1.pack(padx=10,pady=10)
mainloop()