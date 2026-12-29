def largest(nums):
    largest_num = 0
    for num in nums:
        if num >= 0 and num >= largest_num:
            largest_num = num
    return largest_num

nums = [10,20,405,30]
print(largest(nums))