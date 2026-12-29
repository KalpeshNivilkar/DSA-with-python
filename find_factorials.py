customers = [
    {"name": "Amit", "city": "patna"},
    {"name": "Rahul", "city": "Delhi"},
    {"name": "Neha", "city": "patna"},
    {"name": "Priya", "city": "Mumbai"},
    {"name": "Raj", "city": "Delhi"}

]
def find_city_count_of_emp(customers):
    count = {}
    for customer in customers:
        city = customer["city"]
        if city in count:
            count[city] += 1
        else:
            count[city] = 1
    return count
    
print(find_city_count_of_emp(customers))
   
    