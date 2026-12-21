def summation(values):
    sum = 0
    for x in values:
        sum =sum + x
    print("summation is:",sum)    

def main():
    data =[]
    
    size = int(input("enter number of elemensts: "))
    print("plese enter the elements")

    for i in range(size):
        No = int(input())
        data.append(No)

    summation(data)    


    
if __name__ =="__main__":
    main()