def multi(No1,No2):
    Ans = No1 * No2
    return Ans

def main():
    No1 = int(input("Enter first number:"))
    No2 = int(input("Enter second number:"))
    Result = multi(No1,No2)
    print("Multiplication is:",Result)

if __name__ == "__main__":
    main()
