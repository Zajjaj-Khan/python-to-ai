num = int(input("Enter the Number please: "))

match num:
    case n if 1<=n<=10:
        for i in range(1,11):
            print(f"{n} * {i} = {n*i}")

    case _:
        print("Please insert a number between 1 and 10")