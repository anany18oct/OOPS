#This is Multi-Level Inheritance Example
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

class C(B):
    def feature5(self):
        print('Feature 5 is working')
    
    def feature6(self):
        print('Feature 6 is working')
c=C()
c.feature1()
c.feature2()
c.feature3()
c.feature4()
c.feature5()
c.feature6()