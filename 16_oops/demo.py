# OOP - Object Oriented Programming

#Class - Blue Print
class Student:

    #Student has something (vatiable)
    student_name = "Prince"
    student_email = "prince@gmail.com"

    #Student Does something (Methods)
    def student_studeis():
        print("Student Is Studying Pyrhon")


#  This is function as it's outside the class
# def student_studeis():
        # print("Student Is Studying Pyrhon")


# To Use This Class, We need Object
student_object = Student()

# print("Student name :",student_name) # NameError: name 'student_name' is not defined
# print("Student name :",student_email) # NameError: name 'student_email' is not defined


print("Student name :",student_object.student_name) 
print("Student email :",student_object.student_email) 

# student_studies() # NameError: name 'student_studies' is not defined




# student_object.student_studeis() # TypeError: Student.student_studeis() takes 0 positional arguments but 1 was given


print("="*50)


#Class - Blue Print
class Student:

    #Student has something (vatiable)
    student_name = "Prince"
    student_email = "prince@gmail.com"

    #Student Does something (Methods)
    # Self is object referance
    def student_studeis(self):
        print("Student Is Studying Pyrhon")
        print("Student name :",student_object.student_name) # object
        print("Student email :",self.student_email) # Self is also object # recommended

# To Use This Class, We need Object
student_object = Student()


student_object.student_studeis() 


print("="*50)

# Work With multiple object
#Class - Blue Print
class Student:

    #Student has something (vatiable)
    student_name = "Prince"
    student_email = "prince@gmail.com"

    #Student Does something (Methods)
    # Self is object referance
    def student_studeis(self):
        print("Student Is Studying Pyrhon")
        print("Student name :",student_object.student_name) # object
        print("Student email :",self.student_email) # Self is also object # recommended

# To Use This Class, We need Object
student_prince = Student()
student_prince.student_studeis() 

student_shubh = Student()
student_shubh.student_studeis() 

student_parth = Student()
student_parth.student_studeis() 

print("="*50)

# Work With multiple object Using Constructor
#Class - Blue Print
class Student:

    #Student has something (vatiable)
    # student_name = "Prince"
    # student_email = "prince@gmail.com"

    #Constructor 
    def __init__(self,student_name,student_email):
        print("Called Constructor")
        self.student_name = student_name
        self.student_email = student_email


    #Student Does something (Methods)
    # Self is object referance
    def student_studeis(self):
        print("Student Is Studying Pyrhon")
        print("Student name :",self.student_name)  # recommended

        print("Student email :",self.student_email)  # recommended

# To Use This Class, We need Object
# student_prince = Student() #TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
print("="*50)
student_prince = Student("Prince","prince@gmail.com") 
student_prince.student_studeis() 

print("="*50)
student_shubh = Student("shubh", "shubh@gmail.com")
student_shubh.student_studeis() 
print("="*50)

student_parth = Student("parth","parth@gamil.com")
student_parth.student_studeis() 

print("="*50)




# Instance Members (Associated With Objects)
# Work With multiple object Using Constructor
#Class - Blue Print
class Student:

    #Constructor 
    def __init__(self,student_name,student_email):
        print("Called Constructor")
        # Instance Variable are  self.student_name  &  self.student_email 
        self.student_name = student_name
        self.student_email = student_email


    #Student Does something (Methods)
    # Self is object referance
    # Instance Method student_studeis
    def student_studeis(self):
        print("Student Is Studying Pyrhon")
        # Instance Variable 
        print("Student name :",self.student_name)  # recommended
        print("Student email :",self.student_email)  # recommended

# To Use This Class, We need Object
# student_prince = Student() #TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
print("="*50)
student_prince = Student("Prince","prince@gmail.com") 
student_prince.student_studeis() 

print("="*50)
student_shubh = Student("shubh", "shubh@gmail.com")
student_shubh.student_studeis() 
print("="*50)

student_parth = Student("parth","parth@gamil.com")
student_parth.student_studeis() 

print("="*50)





# Class Members (Associated With Objects)
# Instance Members (Associated With Objects)
# Work With multiple object Using Constructor
#Class - Blue Print
class Student:

    # Class Variable - shared by all Objects
    institute_name = "Sheriyansh"

    #Constructor 
    def __init__(self,student_name,student_email):
        print("Called Constructor")
        # Instance Variable are  self.student_name  &  self.student_email 
        self.student_name = student_name
        self.student_email = student_email


    #Student Does something (Methods)
    # Self is object referance
    # Instance Method student_studeis
    def student_studeis(self):
        print("Student Is Studying Pyrhon")
        # print("Institute Name is :",self.institute_name)# Not Recommended
        print("Institute Name is :",Student.institute_name)# Recommended
        # Instance Variable 
        print("Student name :",self.student_name)  # recommended
        print("Student email :",self.student_email)  # recommended

    # Class Method, acts on class veriables
    @classmethod 
    def change_institute_name(cls,new_institute_name):
     cls.institute_name = new_institute_name    

# To Use This Class, We need Object
# student_prince = Student() #TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
print("="*50)
student_prince = Student("Prince","prince@gmail.com") 
student_prince.student_studeis() 

print("="*50)
student_shubh = Student("shubh", "shubh@gmail.com")
student_shubh.student_studeis() 
print("="*50)

student_parth = Student("parth","parth@gamil.com")
student_parth.student_studeis() 

print("="*50)



print("="*50)
Student.change_institute_name("Sheriyansh Coding")

student_prince = Student("Prince","prince@gmail.com") 
student_prince.student_studeis() 

print("="*50)
student_shubh = Student("shubh", "shubh@gmail.com")
student_shubh.student_studeis() 
print("="*50)

student_parth = Student("parth","parth@gamil.com")
student_parth.student_studeis() 

print("="*50)







# Static Members (Not Associated With Classes & Objects)
# Class Members (Associated With Objects)
# Instance Members (Associated With Objects)
# Work With multiple object Using Constructor
#Class - Blue Print
class Student:

    # Class Variable - shared by all Objects
    institute_name = "Sheriyansh"

    #Constructor 
    def __init__(self,student_name,student_email):
        print("Called Constructor")
        # Instance Variable are  self.student_name  &  self.student_email 
        self.student_name = student_name
        self.student_email = student_email


    #Student Does something (Methods)
    # Self is object referance
    # Instance Method student_studeis
    def student_studeis(self):
        print("Student Is Studying Pyrhon")
        # print("Institute Name is :",self.institute_name)# Not Recommended
        print("Institute Name is :",Student.institute_name)# Recommended
        # Instance Variable 
        print("Student name :",self.student_name)  # recommended
        print("Student email :",self.student_email)  # recommended

    # Class Method, acts on class veriables
    @classmethod 
    def change_institute_name(cls,new_institute_name):
     cls.institute_name = new_institute_name    

    # Static Method 
    @staticmethod
    def something():
        print("I do something that is Not Associated With Classes & Objects")


# To Use This Class, We need Object
# student_prince = Student() #TypeError: Student.__init__() missing 2 required positional arguments: 'student_name' and 'student_email'
print("="*50)
student_prince = Student("Prince","prince@gmail.com") 
student_prince.student_studeis() 

print("="*50)
student_shubh = Student("shubh", "shubh@gmail.com")
student_shubh.student_studeis() 
print("="*50)

student_parth = Student("parth","parth@gamil.com")
student_parth.student_studeis() 

print("="*50)



print("="*50)
Student.change_institute_name("Sheriyansh Coding")

student_prince = Student("Prince","prince@gmail.com") 
student_prince.student_studeis() 

print("="*50)
student_shubh = Student("shubh", "shubh@gmail.com")
student_shubh.student_studeis() 
print("="*50)

student_parth = Student("parth","parth@gamil.com")
student_parth.student_studeis() 

print("="*50)
Student.something()
print("="*50)
