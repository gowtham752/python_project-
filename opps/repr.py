class Student:
    
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def  __repr__(self):
        retrun(f"name:{self.name}age:{self.age}")
         
s1=Student("gowtham",18)

print(repr(s1)) 
