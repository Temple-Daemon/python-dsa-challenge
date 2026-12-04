#find the largest number
def find_largest(numbers):
    if not numbers:
        return None
    largest = numbers[0]
    for number in numbers:
        if number >= largest:
            largest = number
    return largest
print(find_largest([12, 5, 18, 7, 20, 3, 18, 9]))         
print(find_largest([-8, -3, -15, -1, -6]))
print(find_largest([4, 9, 2, 9, 5, 1]))
print(find_largest([7]))
print(find_largest([])) 
print("\n")

# find the smallest number
def find_smallest(numbers):
    if not numbers:
        return None
    smallest = numbers[0]
    for number in numbers:
        if number <= smallest:
            smallest = number
    return smallest
print(find_smallest([12, 5, 18, 7, 20, 3, 18, 9]))
print(find_smallest([-8, -3, -15, -1, -6]))
print(find_smallest([4, 9, 2, 9, 5, 1]))
print(find_smallest([7]))
print(find_smallest([]))
print("\n")

#calculate the sum of numbers in the list
def calculate_sum(numbers):
    if not numbers:
        return 0
    sum = 0
    for number in numbers:
        sum = sum + number
    return sum        
print(calculate_sum([12, 5, 18, 7, 20, 3, 18, 9]))
print(calculate_sum([-8, -3, -15, -1, -6]))
print(calculate_sum([4, 9, 2, 9, 5, 1]))
print(calculate_sum([7]))
print(calculate_sum([]))
print("\n")

#count the even numbers in the list
def count_even(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 0:
            count = count + 1
    return count
print(count_even([12, 5, 18, 7, 20, 3, 18, 9]))
print(count_even([-8, -3, -15, -1, -6]))
print(count_even([4, 9, 2, 9, 5, 1]))
print(count_even([7]))
print(count_even([])) 
print("\n") 

def analyze_numbers(numbers):
    largest = find_largest(numbers)
    smallest = find_smallest(numbers)
    sum = calculate_sum(numbers)
    even_count = count_even(numbers)

    return (largest, smallest, sum, even_count)
print(analyze_numbers([12, 5, 18, 7, 20, 3, 18, 9]))
print(analyze_numbers([-8, -3, -15, -1, -6]))
print(analyze_numbers([4, 9, 2, 9, 5, 1]))
print(analyze_numbers([7]))
print(analyze_numbers([]))   
    