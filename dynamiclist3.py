
def main():
    data =[]
    
    size = int(input("enter number of elemensts: "))
    print("plese enter the elements")

    for i in range(size):
        No = int(input())
        data.append(No)


    sum = 0

    for x in data:
        sum =sum + x

    print("summation is :",sum) 
       
if __name__ =="__main__":
    main()