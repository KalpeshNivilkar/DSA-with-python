'''# store frequency

def store_freq(nums):
    n = len(nums)
    freq_map = {}

    for i in range(n):
        if nums[i] in freq_map:
            freq_map[nums[i]] += 1
        else:
            freq_map[nums[i]] = 1
    return freq_map

nums = [1,2,3,1,1,1,1,2,2,3,3]
print(store_freq(nums))


# method 2
def store_freq_2(nums):
    hash_map = {}
    n = len(nums)

    for i in range(n):
        hash_map[nums[i]] = hash_map.get(nums[i],0)+ 1
    return hash_map
nums = [1,2,3,1,1,1,1,2,2,3,3]
print(store_freq(nums))



# store frequency in dictionary
def store_freq(nums):
    freq_dict = {}
    for i in range(len(nums)):
        if nums[i] in freq_dict:
            freq_dict[nums[i]] += 1
        else:
            freq_dict[nums[i]] = 1
    return freq_dict

nums = [1,2,3,1,1,1,1,2,2,1,1]
print(store_freq(nums))


# method no 2

def sec_method(nums):
    n = len(nums)
    freq_map = {}
    for i in range(n):
        freq_map[nums[i]] = freq_map.get(nums[i],0) +1
    return freq_map
nums = [1,2,3,1,1,1,1,2,2,1,1]
print(sec_method(nums))
'''

     


def store_freq(nums):
    my_dict = {}
    n = len(nums)

    for i in range(n):
        if nums[i] in my_dict:
            my_dict[nums[i]] += 1
        else:
            my_dict[nums[i]] = 1
    return my_dict
nums = [10,21,21,21,11]
print(store_freq(nums))



# second method 
def store_freq(nums):
    my_table = {}
    n = len(nums)

    for i in range(n):
        my_table[nums[i]] = my_table.get(nums[i],0) +1
    return my_table
nums = [10,21,21,21,11]
print(store_freq(nums))


def store_freq(ls):
    
    my_dict = dict()
    for el in ls:
        my_dict[el] = my_dict.get(el,0) + 1
    return my_dict
lists = [12,45,32,11,11]
print(store_freq(lists))


customers = [
    {"name": "Amit", "city": "patna"},
    {"name": "Rahul", "city": "Delhi"},
    {"name": "Neha", "city": "patna"},
    {"name": "Priya", "city": "Mumbai"},
    {"name": "Raj", "city": "Delhi"}

]
def find_city_count_emp(customers):
    count = {}
    for customer in customers:
        city = customer["city"]
        if city in count:
            count[city] += 1
        else:
            count[city] = 1
    return count
    
print(find_city_count_emp(customers))

def find_city_count_of_emp(customers):
    count = {}
    for cutsomer in customers:
        city = customers["city"]
        if city in count:
            count[city] += 1
        else:
            count[city] = 1
    return count


