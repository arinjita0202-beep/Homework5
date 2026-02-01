try:
    age=int(input("Enter your age: "))
    print("Your age is",age)
except ValueError as ex:
    print("Exeption: ",ex)