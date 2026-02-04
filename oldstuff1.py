from tkinter import *
root = Tk()
root.title('even or odd')

root.geometry('400x400')
root.configure(background = 'snow')

enter_number = Entry(root)
enter_number.place(relx = 0.5, rely = 0.4, anchor = CENTER)

label = Label(root, text = 'Number is: ', bg = 'light yellow', fg = 'black')

def numberconverter():
    
    input_number = int(enter_number.get())
                  
    if(input_number % 2) == 0:
            label['text'] = 'even'
        
    else:
            label['text'] = 'odd'
            
btn = Button(root,text = "Show if number is even or odd: ", command = numberconverter, bg = 'gold', fg = 'black')
btn.place(relx = 0.5, rely = 0.5, anchor = CENTER)

label.place(relx = 0.5, rely = 0.6, anchor = CENTER)

root.mainloop()