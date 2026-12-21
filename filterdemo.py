def cheakeven(No):
    return (No % 2 ==0)

    
def main():
    data = [1,2,3,4,5,6,]
    print("input data :",data)
    Fdata = list(filter(cheakeven,data))
    
    print ("data after filter: ",Fdata)
if __name__ == "__main__":
    main()    