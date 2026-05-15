#Bank functions made using simmple GUI

from tkinter import *

currentbalance = 1000

def current_balance():
    global currentbalance
    lable2 = Label(window, text=f"The Current Balance is {currentbalance}")
    lable2.grid(row=9,column=9,pady=20)


def Deposit():
    global currentbalance
    print("Deposit Complete")
    value1 = int(entry1.get())
    if value1 < 0 :
        updateMessage("Invalid Input")             
    else:
        currentbalance += value1
    
    current_balance()
    
    entry1.delete(first=0 ,last=END)

def Withdraw():
    global currentbalance
    print("Withdrawl complete")
    value2 = int(entry2.get())
    if value2 < 0 :
        updateMessage("Invalid Input")
            
    elif value2 > currentbalance:
        updateMessage("Insufficient Amount")
    
    else:
        currentbalance -= value2
    
    current_balance()
    entry2.delete(first=0 ,last=END)


def updateMessage(msg):
    message.config(text=msg)

window = Tk()

window.title("Bank")
window.geometry("1000x500")

lable=Label(window,text="Welcome to the Bank!")
lable.grid(row=1,column=1)

entry1 = Entry(window)
entry1.grid(row=3 ,column=6,padx=125,pady=50)
entry2 = Entry(window)
entry2.grid(row=3 ,column=12,padx=125,pady=50)

message = Label(window,text="")        
message.grid(row=6,column=9,pady=20)

lable2 = Label(window, text=f"The Current Balance is {currentbalance}")
lable2.grid(row=9,column=9,pady=20)

button1 = Button(window, text="Deposit", command=Deposit)
button1.grid(row=5 ,column=6,padx=150,pady=50)
button2 = Button(window, text="Withdraw", command=Withdraw)
button2.grid(row=5 ,column=12,padx=150,pady=50)




current_balance()
window.mainloop()