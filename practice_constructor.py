class Employee:

    def __init__(self,salary,profile):
        self.salary=salary
        self.profile=profile

    def printEmployeeDetails(self):
        print('Salary of an Employee :',self.salary)
        print('Profile of an Employee :',self.profile)

emp1 = Employee('23000','Jr.Quality Analyst')
emp2 = Employee('25000','Jr.Quality Analyst')
emp3 = Employee('27000','Jr.Quality Analyst')
emp4 = Employee('27000','Jr.Quality Analyst')

emp1.printEmployeeDetails()
emp2.printEmployeeDetails()
emp3.printEmployeeDetails()
emp4.printEmployeeDetails()