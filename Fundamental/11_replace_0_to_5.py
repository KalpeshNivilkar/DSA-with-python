'''def replace_zero_to_five(num):
    if num == 0:
        return 5
    return int(str(num).replace('0','5'))

print(replace_zero_to_five(1020))


# without using the methods of string

"""def replace_zero_to_five(num):
    if num == 0:
        return 5
    
    result = 0
    place = 1

    while num > 0:
        digit = num % 10
        if digit == 0:
            digit = 5
    
        result += digit * place
        place *= 10
        num //= 10
    return result

print(replace_zero_to_five(1020))"""



def replace_number(num):
    if num == 0:
        return 5
    
    result = 0
    place = 1

    while num > 0:
        digit = num % 10
        if digit == 0:
            digit = 5
        result += digit * place
        place *= 10
        num //= 10
    return result
print(replace_number(1000))


def replace_number(num):
    if num == 0:
        return 5
    result = 0
    place = 1

    while num > 0:
        digit = num % 10
        if digit == 0:
            digit = 5
        
        result += digit * place
        place *= 10
        num //= 10
    return result
print(replace_number(280))
'''
def replaceZeroToNull(num):
    if num == 0:
        return 5
    
    result = 0
    place = 1

    while num > 0:
        digit = num % 10
        if digit == 0:
            digit = 5
        
        result += digit * place
        place *= 10
        num //= 10

    return result
print(replaceZeroToNull(280000))


def replacezerotofive(num):
    result = 0
    place = 1

    while num > 0:
        last_digit = num % 10
        if last_digit == 0:
            last_digit = 5

        result += place * last_digit
        place *= 10
        num = num // 10
    return result
num = 290000
print(replacezerotofive(num))







def replace_zeros_by_five(num):
    result = 0
    place = 1

    while num > 0:
        last_digit = num % 10
        if last_digit == 0:
            last_digit = 5

        result += place * last_digit
        place *= 10
        num = num // 10
    return result
num = 230000
print(replace_zeros_by_five(num))