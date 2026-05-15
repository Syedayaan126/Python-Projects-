from tkinter import *

window = Tk()
window.title("To DO APP!")
window.geometry("1000x500")

lists = {}
n_list = []
lable_list = []

def add():
    global lists


    item = entry.get()
    
    no = len(lists)
    lists[no+1] = item 
    print(lists)
    display()
    entry.delete(first=0 ,last=END)

def removeItem():
    global lists
    no = int(entry2.get())
    del lists[no]
    print(lists)
    display()
    
def remove():
    global lists 
    global n_list
    no = int(entry2.get())
    temp = lists[no]
    no2 = len(n_list)
    n_list.append(temp)
    lists[no] = ""
    for i in lists:
        if i > no:
            lists[i-1]=lists[i]
    no3=len(lists)
    lists[no3] = None
    display()
    entry2.delete(first=0 ,last=END)
    print(lists)


def display():
    global lists
    print(f"List in display {lists} ")
    if len(lable_list) > 0:
        for lable in lable_list:
            lable.destroy()
        lable_list.clear()
    for i in lists:
        lable = Label(window, text=f"{i}   :   {lists[i]}")
        lable_list.append(lable)
        lable.grid(row=i+3,column=6)


    





Title = Label(window,text = "TO DO APP")
Title.grid(row=1, column=3 , padx= 20, pady=20)

entry = Entry(window)
entry.grid(row=2, column=2 , padx= 20, pady=20)

entry2 = Entry(window)
entry2.grid(row=3, column=2 , padx= 20, pady=20)

for i in lists:
    lable2 = Label(window, text=f"{lists[i]}")
    lable2.grid(row=i+2,column=6,pady=5)



add_button = Button(window,text= "Remove", command=removeItem)
add_button.grid(row=3, column=3 , padx= 20, pady=20)

Title = Label(window,text = "Enter the item number to remove")
Title.grid(row=3, column=4 , padx= 20, pady=20)

add_button = Button(window,text= "ADD", command=add)
add_button.grid(row=2, column=3 , padx= 20, pady=20)









window.mainloop()