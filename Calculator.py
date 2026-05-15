from tkinter import *

def btnClick(row, col):
    value = buttons[row][col]
    if value == "AC":
        numbers.clear()
        changeLable()
        return
    numbers.append(value)
    changeLable()


def changeLable():
    str = ""
    for n in numbers:
        str += n
    label.config(text=str)


def enter():
    print(numbers)
    print("Enter is clicked")
    str = ""
    for n in numbers:
        str += n
    
    print(str)
    print(eval(str))
    label.config(text=eval(str))


window = Tk()
window.title("Calculator")
window.geometry("500x500")

numbers = []

buttons= [("7","8","9","+"),
          ("4","5","6","-"),
          ("1","2","3","*"),
          ("AC","0",".","/")]
# button_sys={
#     buttons[0][0] : "7",
#     buttons[0][1] : "8",
#     buttons[0][2] : "9",
#     buttons[0][3] : "+",
#     buttons[1][0] : "4",
#     buttons[1][1] : "5",
#     buttons[1][2] : "6",
#     buttons[1][3] : "-",
#     buttons[2][0] : "1",
#     buttons[2][1] : "2",
#     buttons[2][2] : "3",
#     buttons[2][3] : "*",
#     buttons[3][0] : "AC",
#     buttons[3][1] : "0",
#     buttons[3][2] : ".",
#     buttons[3][3] : "/",
# }


label = Label(window, text="")
label.grid(row=0, column=0, columnspan=3)

for i in range(1,5):
    for j in range(1,5):
        #temp = button_sys
        btn = Button(window, text=buttons[i-1][j-1], command= lambda row=i-1, col=j-1 : btnClick(row, col), width=5, height=5)
        btn.grid(row=i, column=j, padx=10, pady=10)
        #buttons.append(btn)
        
enterBtn = Button(window, text="Enter", command=enter)
enterBtn.grid(row=6, column=1)




window.mainloop()