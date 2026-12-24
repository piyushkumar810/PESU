numbers = [10, 20, 30, 40, 40]
unique_numbers = list(set(numbers))
unique_numbers.sort(reverse=True)
if len(unique_numbers) >= 2:
    print(unique_numbers[1])
else:
    print("Second-largest number does not exist")