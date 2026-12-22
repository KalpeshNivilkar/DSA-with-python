'''# num = 1234
# n = num
# while n > 0:
#     last_digit = n % 10
#     print(last_digit)
#     n = n // 10




def extraction_of_digit(num):
    # num = nums
    while num > 0:
        last_digit = num % 10
        print(last_digit)
        num = num // 10

nums = 123
print(extraction_of_digit(nums))

'''
#extraction of digit


def extraction_of_digit(num):
    n = num
    while n > 0:
        last_digit = n % 10
        print(last_digit)
        n = n // 10
num = 222
# extraction_of_digit(num)
   

# digit extraction
def digit_ex(num):
    n = num
    while n > 0:
        last_Digit = n % 10
        print(f"last digit: {last_Digit}")
        n = n // 10
num = 121
digit_ex(num)