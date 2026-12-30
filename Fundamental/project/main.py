while True:
    print("===== WELCOME TO FUNDAMENTAL CALCULATOR =====")
    print("----------------------------------------------")
    print("1. check even or odd")
    print("2. check prime number")
    print("3. check armstrong number")
    print("4. check leap year")
    print("5. count digits")
    print("6. find sum of digit")
    print("7. factors of number")
    print("8. find largest number")
    print("9. swap two numbers")
    print("10. exit")
    print("-----------------------------------------------")

    choice = int(input("enter your choice: "))
    print(choice)

    if choice == 1:
        num = int(input("enter number: "))
        if num % 2 == 0:
            print(f"{num} is even number")
        else:
            print(f"{num} is odd number")

    if choice == 2:
        def prime_num(num):
            count = 0
            for i in range(1, int(num ** 2.5) + 1):
                if num % i == 0:
                    count += 1
            if count == 1:
                print(f"{num} this is prime number")
            else:
                print(f"{num} this is not prime number")
        num = int(input("enter the number: "))
        prime_num(num)

    if choice == 3:
        def armstrong_num(num):
            n = len(str(num))
            og_num = num
            result = 0
            power = n

            while num > 0:
                last_digit = num % 10
                result += last_digit ** power
                num = num // 10
            if og_num == result:
                print(f"{og_num} this is armstrong number")
            else:
                print(f"{og_num} this is not a armstrong number")
        num = int(input("enter a number: "))
        armstrong_num(num)

    if choice == 4:
        def leap_year(year):
            if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
                print(f"{year} this is a leap year")
            else:
                print(f"{year} this is not a leap year")
        year = int(input("enter a year: "))
        leap_year(year)

    if choice == 5:
        def count_digit(num):
            count = 0
            while num > 0:
                last_digit = num % 10
                count += 1
                num = num // 10
            return (f"the count og digit is {count}")
        num = int(input("enter a number: "))
        print(count_digit(num))

    if choice == 6:
        def summ(num):
            og_num = num
            summ = 0
            while num> 0:
                last_digit = num % 10
                summ += last_digit
                num = num // 10

            return (f"sum of {og_num} digits is: {summ}")
        num = int(input("enter a number: "))
        print(summ(num))

    if choice == 7:
        def factors(num):
            factors_num = []
            for i in range(1,int(num ** 0.5)+1):
                if num % i == 0:
                    factors_num.append(i)
                    if i != num // i:
                        factors_num.append(num // i)
            fact= sorted(factors_num) 
            return (f"this is s list of factors: {fact}")
        num = int(input("enter a number: "))
        print(factors(num))

    if choice == 8:
        def largest(nums):
            largest = nums[0]
            for num in nums:
                if num > largest:
                    largest = num
            return (f"{largest} this is laregest number")
        nums = list(map(int,input("enter numbers:").split()))
        print(largest(nums))

    if choice == 9:
        def swap(num1,num2):
            temp = num1
            num1 = num2
            num2 = temp
            print(f"{num1} this is num1\n{num2} this is num2")
        num1 = int(input("enter num1: "))
        num2 = int(input("enter num2: "))

        swap(num1,num2)

    if choice == 10:
        print("THANK YOU!")
        break


        
