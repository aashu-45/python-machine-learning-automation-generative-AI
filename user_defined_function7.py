def addition(No1, No2):
    result = 0
    result = No1 + No2
    return result
def subtraction(No1, No2):
    result = 0
    result = No1 - No2
    return result

def main():
    value1 = int(input("enter first number :"))
    value2 = int(input("enter second number :"))

    Ans = addition(value1,value2)
    print("addition is : ",result)


    Ans = subtraction(value1,value2)
    print("subtraction is : ",result)

if __name__ =="__main__":
    main()