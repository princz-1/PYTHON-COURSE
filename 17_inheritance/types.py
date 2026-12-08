# Types of inheritance 


# Single Level Inheritance
class Father:
    def house(self):
        print('Has House')
    
class Son(Father):
    def car(self):
            print('Has Car')


son_obj = Son()
son_obj.car()
son_obj.house()

print("="*50)


# Multi Level Inheritance
class Gfather:
    def land(self):
        print('Has land')

class Father(Gfather):
    def house(self):
        print('Has House')
    
class Son(Father):
    def car(self):
            print('Has Car')

son_obj = Son()
son_obj.car()
son_obj.house()
son_obj.land()

print("="*50)


# Multiple Level Inheritance
class Gfather:
    def land(self):
        print('Has land')

class Father(Gfather):
    def house(self):
        print('Has House')

class Mother:
    def gold(self):
         print("Has Gold")
    
class Son(Father,Mother):
    def car(self):
            print('Has Car')

son_obj = Son()
son_obj.car()
son_obj.house()
son_obj.land()
son_obj.gold()


print("="*50)



# Hierarchical Level Inheritance
class Gfather:
    def land(self):
        print('Has land')

class Father(Gfather):
    def house(self):
        print('Has House')

class Mother:
    def gold(self):
         print("Has Gold")
    
class Son(Father,Mother):
    def car(self):
            print('Has Car')

class Daughter(Father):
     def business(self):
          print('Has Business')

son_obj = Son()
son_obj.car()
son_obj.house()
son_obj.land()
son_obj.gold()

daughter_obj = Daughter()
daughter_obj.house()
daughter_obj.land()
daughter_obj.business()
print("="*50)



# Hybrid Level Inheritance
class A:
     def a(self):
          print('A')

class B(A):
     def b(self):
          print('B')

class C(A):
     def c(self):
          print('C')

class D(B,C):
     def d(self):
          print('D')

d_obj = D()

d_obj.a()
d_obj.b()
d_obj.c()
d_obj.d()