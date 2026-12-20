units=int(input("Enter units consumed: "))
if units<=100:
    bill=units*2
    print("Total bill:",bill)
elif units<=200:
    bill=200+(units-100)*3
    print("Total bill:",bill)
else:
    bill=500+(units-200)*5
    print("Total bill:",bill)