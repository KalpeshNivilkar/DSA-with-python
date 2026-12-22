# count digit

'''def count_digit(num):
    freq = 0
    n = num

    while n > 0:
        last_digit = n % 10
        print(last_digit)
        freq += 1
        n = n // 10
    return freq
num = 121
print(count_digit(num))'''



# done 

'''def count_digit(num):
    n = num
    count = 0
    while n > 0:
        last_digit = n % 10
        print(last_digit)
        count += 1
        n = n // 10
    return count
num = 121
print(count_digit(num))'''


def count_using_for(num):
    n = str(num)
    count = 0
    for i in (n):
        if i in n:
            count += 1
    return count
num = 121
print(count_using_for(num))