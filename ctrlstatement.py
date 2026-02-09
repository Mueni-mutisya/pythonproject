nambari=int(input("enter number:"))
if nambari%2==0:
    print(f"{nambari} is even number")
else:
    print(f"{nambari} is odd number")


    # if you have more than one condition
    # create a script that checks the largest no.
num1=int(input("enter the first number:"))
num2=int(input("enter the 2nd number:"))
num3=int(input("enter the 3rd number:"))

if num1>num2 and num2>num3:
        print(f"{num1} is largest")
elif num2>num1 and num1>num3:
            print(f"{num2} is largest")
elif num3>num2 and num2>num1:
         print(f"{num3} is largest")
else:
    print("all of them are the same")