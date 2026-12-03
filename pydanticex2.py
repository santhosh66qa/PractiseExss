from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int
    marks: float
    city: str


# Creating Student object
student1 = Student(
    name="Rahul",
    age=22,
    marks=85.5,
    city="Bangalore"
)

# Accessing object values
print(student1.name)
print(student1.age)
print(student1.marks)
print(student1.city)