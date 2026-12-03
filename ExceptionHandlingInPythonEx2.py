
try:
    #a= 3+3
    a = "rtes"+3
    print(a)
    print("This is try block")

except Exception as x:
    print(x)
    print("this is except block")
finally:
    print("Finally block prints or executes always")