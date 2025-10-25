n=int(input("Enter n :"))

while(n!=0):
    a=int(input("Enter a:"))
    b=int(input("Enter b:"))
    operation=input("Enter which operation you want to perform Add/Sub/mult/div:")

    if(operation=="Add"):
        print("Sum:",a+b)

    elif(operation=="Sub"):
        print("Difference:",a-b)

    elif(operation=="mult"):
        print("Product:",a*b)

    elif(operation=="div"):
        print("Quotient:",a/b)

    else:
        print("Invalid input by the user")

    n=n-1