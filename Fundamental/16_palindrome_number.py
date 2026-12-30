# """
# def isPalindrome(x):
        
        
#     if x < 0:
#         return False
        
#     original = x
#     reversed_num = 0
        
#     while x > 0:
#         digit = x % 10
#         reversed_num = reversed_num * 10 + digit
#         x = x // 10
        
#     return original == reversed_num
# print(isPalindrome(121))



# def palindrome(n):
#     if n < 0:
#         return False
    
#     original = n
#     rev_num = 0
#     while n > 0:
#         digit = n % 10
#         rev_num = rev_num * 10 + digit
#         n = n // 10
#     return original == rev_num
# print(palindrome(29))"""

# def ispalindrome(num):
#     og_number = num
#     rev_number = 0
#     if num <= 0:
#         return False
#     while num > 0:
#         digit = num % 10
#         rev_number = rev_number * 10 + digit
#         num = num // 10
    
#     if rev_number == og_number:
#         return True
#     return False
# num = 121
# print(ispalindrome(num))


# def is_palindrome(num):
#     og_num = num
#     rev_num = 0

#     while num > 0:
#         last_digit = num % 10
#         rev_num = rev_num * 10 + last_digit
#         num = num // 10
#     if rev_num == og_num:
#         return True
#     return False

# num = 1213
# print(is_palindrome(num))




# # palindrome number

# def is_palindrome(num):
#     og_num = num
#     rev_num = 0

#     while num > 0:
#         last_digit = num % 10
#         rev_num = rev_num * 10 + last_digit
#         num = num // 10
    
#     if rev_num == og_num:
#         return True
#     return False
# num = 121
# print(is_palindrome(num)) 





# def palindrome_num(num):
#     og_num = num
#     rev_num = 0

#     while num > 0:
#         last_digit = num % 10
#         rev_num = rev_num * 10 + last_digit
#         num = num // 10

#     if og_num == rev_num:
#         return True
#     return False
# num = 121
# print(palindrome_num(num))




num = 121
rev_num = ''.join(reversed(str(num)))

if num == rev_num:
    print(True)
else:
    print(False)


def palindrome_num(num):
    og_num = num
    rev_num = 0

    while num > 0:
        last_digit = num % 10
        rev_num = rev_num * 10 + last_digit
        num = num // 10

    if og_num == rev_num:
        return True
    return False
    
num = 121
print(palindrome_num(num))
   
def palindrome_num(num):
    og_num = num
    rev_num = 0

    while num > 0:
        last_digit = num % 10
        rev_num = rev_num * 10 + last_digit
        num = num // 10
    if rev_num == og_num:
        return True
    return False
num = 1213
print(palindrome_num(num))