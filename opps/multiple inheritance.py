class person:
     def __init__(self,name,age):
          self.name=name
          self.age=age

class student(person):
    def __init__(self, name, age,roll_no):
         super().__init__(name, age)
         self.roll_no=roll_no
         
class marks:
    def __init__(self, m1, m2, m3):
         self.m1=m1
         self.m2=m2
         self.m3=m3
        
class Result(student,marks):
    def __init__(self, name, age, roll_no,m1,m2,m3):
        student.__init__(self,name,age,roll_no)
        marks.__init__(self,m1,m2,m3)    
    def display(self):
        total= self.m1+self.m2+self.m3 
        
        print("name",self.name)   
        print("age",self.age)
        print("roll_no",self.roll_no)
        print("total marks",total)
    
r=Result("gowtham",18,190,90,82,55)
r.display()    
                  