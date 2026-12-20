def Area(radious,PI):
    Result = None

    Result = PI * radious *radious
    return Result

def main():
    Ans = Area(10.5,3.14)
    print(Ans)

    Ans = Area(PI=3.14,radious=10.5)
    print(Ans)
        

if __name__ == "__main__":
    main()    
