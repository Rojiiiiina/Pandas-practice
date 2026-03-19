# if statement practice
# a = int(input("Enter a number:"))

# if a>0:
#     print("positibe")
# else:
#     print("negative")    


# for loop 
# for i in range(10,1):
#     print(i)

# frunctions
# def check_score(score):
#     if score >= 40:
#         return "Passed"
    
# result = check_score(85)\
    # class and object
# class JobApplication:
#     def __init__(self, company_name, status='pending'):
#         self.company = company_name
#         self.status = status
#     def update_status(self, new_status):
#         self.status = new_status
#         print (f"Status is updated for {self.company}!")
        
#     def display(self):
#         print (f"Application for {self.company}is currently{self.status}.")

# my_job = JobApplication("Google","Applied")

# my_job.display()

# my_job.update_status("Interview scheduled")

# my_job.display()
         
from collections import deque

queue = deque()

queue.append(1)
queue.append(2)

queue.popleft()
        
        

  











# class Animal:
#     def __init__(self,habitat):
#         self.habitat = habitat
    
#     def print_habitat(self):
#         print(self.habitat)
    
#     def sound(self):
#         print("Some Animal Sound")  

# class Dog(Animal):
#     def __init__(self):
#         super().__init__("kennel")
    
#     def sound(self):
#         print("Woof woof!")
        
# x = Dog()
# x.print_habitat()
# x.sound()   


                      

