from tkinter import *

root = Tk()
root.title('ASCII')
root.geometry('500x600')
root.configure(bg = 'snow')

enter_word = Entry(root)
enter_word.place(relx=0.5, rely=0.4, anchor=CENTER)

l1 = Label(root,text = 'Name in ASCII: ', bg = 'light yellow', fg = 'black')

def asciiConverter():
    input_word = enter_word.get()
    for letter in input_word:
        l1['text'] += str(ord(letter)) + ', '
        
btn = Button(root, text = 'Show name in ASCII: ', command = asciiConverter, bg = 'gold', fg = 'black')
btn.place(relx = 0.5, rely = 0.5, anchor = CENTER)
l1.place(relx = 0.5, rely = 0.6, anchor = CENTER) 

root.mainloop()