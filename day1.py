#Tokens and statements
name="Sahasra"
age=20
city="Hyderabad"
print(name)
print(age)
print(city)

#Identifiers
student_name="Tara"
student_age=20
student_marks=80
print(student_name)
print(student_age)
print(student_marks)

#Single line comments
#the program prints a 3-line code
#It prints statements
#every line printed in a separate line
print("Welcome to Python")
print("I am learning programming")
print("Python is easy to learn")


#variables
name="sahasra" 
age=20
height=5.2
is_student=True
print(name)
print(age)
print(height)
print(is_student)

#multiple assignment
name,age,city="Sahasra",21,"warangal"
print("Name:",name)
print("Age:",age)
print("City:",city)

#Reassignment
age=21
print(age)
age=25
print(age)

#Swapping variables
a,b=10,20
print("Before:",a,b)
a,b=b,a
print("After:",a,b)


#keywords
import keyword
print(keyword.kwlist)
print(len(keyword.kwlist))


#Deleting variables
name="sahasra" 
print(name)
del name
print(name)