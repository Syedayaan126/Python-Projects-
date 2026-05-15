#Overtime salary addition

class data:
    def __init__(self):
        

        self.employees = {}

    def add(self , name , id, salary, position , No):
        Employee = {"Name" : name ,
                    "ID"   : id ,
                    "Salary": salary , 
                    "Position" : position}
        

        self.employees[No] = Employee

    def increace_salary(self,No):
        amt_hrs = int(input("Amount of hours worked: "))

        extra_hrs = amt_hrs - 50

        x = self.employees[No]["Salary"]

        overtime_amt = extra_hrs *(x/50)

        Total = x + overtime_amt

        return Total
    
    def Display(self):
        print(self.employees)



#, name , id, salary, position , No




Employee = data()
Employee.add("Adam" , "E7876" , 50000 , "Accounting" , 1)

Employee.add("Jones" , "E7499" , 45000 , "Research" , 2)

Employee.add("Martin" , "E7900" , 50000 , "Sales" , 3)

Employee.add("Smith" , "E7698" , 55000 , "Operations" , 4)
 


def main():

    z = 0 

    while z == 0:
        X  = input("What would you like to do:- \n Enter 'c' to calculate overtime. \n  Enter'd' to display list. \n Press 'x' to exit : ")
        if X == "d":
            Employee.Display()  

        elif X == "c":
                      
            a = int(input("Enter the Employee No: "))
            b = Employee.increace_salary(a)
            print(b)



        elif X == "x":
            break

        else:
            print("Invalid Command!")

    print("Done")


main()



#Employee.Display()
