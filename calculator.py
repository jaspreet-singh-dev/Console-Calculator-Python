def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b

try:
    
    while True:
        print("======Welcome To Python Calculator======")
        
        print("1.Addition")
        print("2.Subtraction")
        print("3.Multiplication")
        print("4.Division")
        print("5.Exit")

        choice=int(input("Select Operation(1/2/3/4/5):"))
        if choice==5:
            break
        a=float(input("Enter the first number:"))
        b=float(input("Enter the second number:"))
    
        if choice==1:
            print(add(a,b))
        elif choice==2:
            print(subtract(a,b))
        elif choice==3:
            print(mul(a,b))
        elif choice==4:
            print(div(a,b))
        else:
            print("Please Select a valid operation!")

except ValueError:
    print("Please enter a valid number!")
except ZeroDivisionError:
    print ("Division by Zero not allowed!")
finally:
    print("Thanks for using calculator!")