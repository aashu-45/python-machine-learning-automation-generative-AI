def Addition(No1,No2):
    result = None
    
    result  =No1 + No2
    return result
def main():
    ans = Addition(10,11)
    print(ans)

    ans = Addition(10.2,11.5)
    print(ans)

    ans = Addition("jay","ganesh")
    print(ans)

if __name__ == "__main__":
    main()