# Private Access

class A:
    def __init__(self,a):
        self.__a = a  # Private i.e __ special number convention or prefix
class B(A):
    def showA(self):
        a = A(10)
        print(a.__a) # Accessing Private Data in Sub Class 

obj = B(10) 

# obj.showA()



# Protected Access

class A:
    def __init__(self,a):
        self._a = a  # protected i.e _ special number convention or prefix
class B(A):
    def showA(self):
        a = A(10)
        print(a._a) # Accessing Protected Data in Sub Class 

obj = B(10) 

obj.showA()


