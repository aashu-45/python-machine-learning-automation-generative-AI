

def main():
    data =[]
    
    size = int(input("enter number of elemensts: "))
    print("plese enter the elements")

    for i in range(size):
        No = int(input())
        data.append(No)


    print("user entered data :",data) 


if __name__ =="__main__":
    main()