numbers = list(map(int, input("Enter numbers separated by space: ").split()))

# Remove duplicates
unique_numbers = list(set(numbers))

if len(unique_numbers) < 2:
    print("Second largest element does not exist.")
else:
    unique_numbers.sort()
    print("Second largest element is:", unique_numbers[-2])


#numbers=list(map(int,input("Enter numbers separated").split()))