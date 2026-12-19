num1=int(input("Enter number 1:"))
num2=int(input("Enter number 2:"))
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice=int(input("Enter operation number(1-4):"))
if choice==1:
    print("Sum of two numbers is",num1+num2)
elif choice==2:
    print("Difference of two numbers is",num1-num2)
elif choice==3:
    print("Multiplication of two number is",num1*num2)
else:
    if num2==0:
        print("Division by Zero error")
    else:
        print("Answer is",num1/num2)