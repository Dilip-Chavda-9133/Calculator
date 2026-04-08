def add(num1,num2):
    return num1 + num2

def sub(num1,num2):
    return num1 - num2

def mul(num1,num2):
    return num1 * num2

def div(num1,num2):
    if(num2==0):
        print("Division is not possible by 0")
    else:
        return num1/num2
    
def mod(num1,num2):
    return num1 % num2

def pow(num1,num2):
    return num1 ** num2
    
while True:
    print("\nSelect the operation that you have to perform\n")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Exit")

    choice = input("Enter Your Choice :")
    if(choice == '7'):
        print("Calculator is closed")
        break
    
    num1 = float(input("Enter the First Number :"))
    num2 = float(input("Enter the Second Number :"))

    if(choice == '1'):
        print("Result :",add(num1,num2))

    elif(choice == '2'):
        print("Result :",sub(num1,num2))

    elif(choice == '3'):
        print("Result :",mul(num1,num2))

    elif(choice == '4'):
        print("Result :",div(num1,num2))

    elif(choice == '5'):
        print("Result :",mod(num1,num2))

    elif(choice == '6'):
        print("Result :",pow(num1,num2))

    else:
        print("Invalid Choice! Try Again Later")