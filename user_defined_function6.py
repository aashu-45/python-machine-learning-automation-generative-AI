def addition(No1, No2):
    result = 0
    result = No1 + No2
    return result
def main():
    value1 = int(input("enter first number :"))
    value2 = int(input("enter second number :"))

    Sum = addition(value1,value2)
    print("Addition is : ",Sum)

