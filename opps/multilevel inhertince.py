class Animal:
    def dog(self):      
       print("dog name is blackly ")
       
class puppy(Animal):
    def display(self):
             print("puppy wants milk")

class bird(puppy):
    def flying(self):
        print("the brid is flyng")  
                            
f=bird()
f.flying()
f.display()
f.dog()
