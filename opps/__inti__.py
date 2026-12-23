class Student:
    
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def display(self):
        print(f"His name is:{self.name}")
        print(f"His age is :{self.age}")
    
s1=Student("gowtham",18)
s1.display()
      