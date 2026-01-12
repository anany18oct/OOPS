# constructor is a class function with double underscore symbol
# __init__() func gets called whenever an object is created
# we can use it to initialize all variable at the time of object creation


class Employee:

    def __init__(self,name,id):
        self.name=name # Class Variable
        self.id = id # Class Variable
        
    def printEmpDetails(self):
        print('Emp Name',self.name)
        print('Emp Id',self.id)

#emp1 is the object of Employee class
emp1=Employee('John',1001)

#emp2 is the object of Employee class
emp2=Employee('Alina',1002)

emp1.printEmpDetails()
emp2.printEmpDetails()
    