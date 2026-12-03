from pydantic import BaseModel, ValidationError
## to put sctrict type(data) validation , "a" is object
#Yes! BaseModel is the parent class (base class) in Pydantic.
#This is called inheritance in Python.

#When you inherit from BaseModel, your class gets Pydantic's built-in features(Automatic data validation, Type checking at runtime, Data conversion where possible.)

#For AI Agent development, this is important because you want the agent to produce structured, validated data rather than arbitrary responses
#When an AI Agent gives an answer, we want the answer in a fixed format with correct data types, not in any random format. Pydantic checks whether the AI Agent's output follows our expected format.
#Pydantic makes sure your AI Agent returns data in the format you expect.

# Ex:
# {
#     "test_name": "Login_Test",
#     "severity": "High",
#     "retry_required": True
# }
# Pydantic checks:
# - Is test_name a string?
# - Is severity a string?
# - Is retry_required a Boolean?
# If the data doesn't match the expected structure, Pydantic raises a validation error.

class Student(BaseModel):
    roll_no: int
    name: str
    branch: str
    dob: str

try:
    a = Student(roll_no="asdfg",name="Santhosh",branch="bca",dob="01/01/2000")
    print(a)
except ValidationError as s:
    print(s)
    print("hi all")