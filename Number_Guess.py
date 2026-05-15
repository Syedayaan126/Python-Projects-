#number guessing game in the form of gui 

from tkinter import *
import random as r 


def guess_the_number():
    global Attempt
    global x   

    guess = int(entry1.get())
    if x == guess :
        updateMessage("You guessed correctly!")
        Attempt += 1
        updateAttempt(Attempt)

    elif x > guess:
        updateMessage("You have guessed too low!")
        Attempt += 1
        updateAttempt(Attempt)

    elif x < guess:
        updateMessage("You have guessed too high!")
        Attempt += 1
        updateAttempt(Attempt)

    elif x < 0 or x > 100:
        updateMessage("Invlaid Number!")

    else:
        updateMessage("Invalid Input!")

    entry1.delete(first=0 ,last=END)
        
def updateMessage(msg):
    message.config(text=msg)

def updateAttempt(amt):
    amtMessage.config(text=f" attempt {amt}")




Attempt = 0

def reset():
    global x 
    global Attempt    
    Attempt = 0
    updateAttempt(Attempt)
    updateMessage("")
    x = 0
    x = r.randint(1,101)
    




window = Tk()
window.title("Number Guessing Game!")
window.geometry("1000x500")


lable1 = Label(window, text = "Welcome to the number guessing game! Guess the Number in the box below!")
lable1.grid(row = 1 , column = 5 , padx = 50)

entry1 = Entry(window)
entry1.grid(row=3 ,column=5,padx=70,pady=50)


button1 = Button(window, text="Guess",command=guess_the_number)
button1.grid(row=5 ,column=5,padx=70,pady=50)
button2 = Button(window, text="Reset ", command=reset)
button2.grid(row=5 ,column=6,padx=70,pady=50)


message = Label(window , text ="")
message.grid(row= 7, column =  5 , padx = 50)


amtMessage = Label(window, text = f"The number of attempt:{Attempt}")
amtMessage.grid(row = 10 , column = 5 , padx = 50)

reset()
print(x)
window.mainloop()

