def chkeven(No):
    return (No % 2==0)

def filterx(Task,Elements):
    Result=[]

    for no in Elements:
        ret = Task(no)

        if (ret ==True):
            Result.append(no)

    return Result
        
def main():
    
    Data =[1,2,3,4,5,6,]
    print("input data :",Data)

    FData=list(filterx(chkeven,Data))
    print("Data after filter :",FData)

if __name__ =="__main__":
    main()     