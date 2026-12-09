# Private Access

class A:
    def __init__(self,a):
        self.__a = a  # Private i.e __ special number convention or prefix


obj = A(10) 

print(obj.a) #AttributeError: 'A' object has no attribute 'a'



