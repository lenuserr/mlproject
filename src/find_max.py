def find_max(numbers):
    if not numbers:
        return None
    max_num = numbers[0]
    for num in numbers[1:]:
        if num > max_num:
            max_num = num
    return max_num


test_numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5]
max_value = find_max(test_numbers)
print(max_value)