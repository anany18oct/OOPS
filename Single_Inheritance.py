# This is single level Inheritance
#Super Class or Parent Class
class A:
    def feature1(self):
        print("feature 1 is working")
    def feature2(self):
        print("Feature 2 is working")   

#Child class or Sub Class
class B(A):
    def feature3(self):
        print('feature 3 is working')
    def feature4(self):
        print('Feature 4 is working') 

a=A()
b=B() 

b.feature1()
b.feature2()
b.feature3()
b.feature4()