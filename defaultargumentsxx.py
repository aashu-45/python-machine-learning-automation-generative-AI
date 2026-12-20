def Area(PI = 3.14,radious):#error
    Result = None

    Result = PI * radious *radious
    return Result

def main():
    Ans = area(10.5)
    print(Ans)

    Ans = Area(10.5,7.5)
    print(Ans)

    Ans = Area(PI=7.5, radious = 10.5)
if __name__ == "__main__":
    main()    
