# Brute force approach
'''def fibonacciNumber(num):#as a limit
    a = 0
    b = 1
    for i in range(1,num+1):
        c = a + b
        a = b
        b = c
        print(c)

fibonacciNumber(10)'''


# optimized Approach
'''def fibonacciNumber(num):
    while num <= 1:
        return num
    else:
        return fibonacciNumber(num - 1) + fibonacciNumber(num - 2)

print(fibonacciNumber(6))'''


"""def fibonacciNumber(n):
    if n <= 1:
        return 1
    
    else:
        return fibonacciNumber(n-1) + fibonacciNumber(n-2)
    
print(fibonacciNumber(19))"""


'''def fibonacciNum(num):
    memo = {}

    def helper(num):
        if num <= 1:
            return num
        
        if num in memo:
            return memo[num]
        
        memo[num] = helper(num-1) + helper(num-2)
        return memo[num]

    return helper(num)


print(fibonacciNum(19))'''


'''def fibo(num):
    a = 0
    b = 1

    for i in range(1,num+1):
        c = a + b
        a = b
        b = c
        print(c)

num = 20
fibo(num)
'''

def fibbo(num):
    if num <= 1:
        return 1
    return fibbo(num-1) + fibbo(num-2)
num = 10
print(fibbo(num))

        




