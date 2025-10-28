def o_d(func):
    def wrapper(x,y):
        print("Performing arithmetic operation....")
        result=func(x,y)
        print("Operation completed.")
        return result
    return wrapper
@o_d
def add(x,y):
    return x+y
@o_d
def divide(x,y):
    if y==0:
        return "Cannot divide by zero!"
    else:
        return x/y
r_a=add(6,7)
print("Result of Addition:",r_a)

r_d=divide(0,0)
print("Result of Division:",r_d)
