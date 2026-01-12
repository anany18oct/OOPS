# Creating Class

class Myclass2:
    a = 10
    def func1(self):
        print("hello")

# Creating Objects
# to access attributes of a class


obj = Myclass2()
obj.func1()
print(obj.a)

# we cam create a mulitple objects of a class

obj1=Myclass2()
obj2=Myclass2()

print(obj1.a)
print(obj2.a)

#python is object oriented programming language
#Classes and objects
# Class is a collection of data and functions
# object is an isntance of a class

class abc:
    a= 50
    def hello(self):
        print("Hello world")
print(abc.a)


class Calculate:
    def add(self,num1 , num2):
        return num1 + num2
    def multiply(self,num1,num2):
        return num1* num2

cal1=Calculate()
print(cal1.add(2,3))
print(cal1.multiply(3,4))