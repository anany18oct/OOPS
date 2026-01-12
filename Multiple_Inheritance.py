#This is Mutliple Inheritance
class A:
    def feature9(self):
        print('Feature 9 is working')
    def feature10(self):
        print('Feature 10 is working')
class B:
    def feature11(self):
        print('Feature 11 is working')
    def feature12(self):
        print('Feature 12 is working')
class C(A,B):
    def feature13(self):
        print('Feature 13 is working')
    def feature14(self):
        print('Feature 14 is working')
c=C()
c.feature9()
c.feature10()
c.feature11()
c.feature12()
c.feature13()
c.feature14()

