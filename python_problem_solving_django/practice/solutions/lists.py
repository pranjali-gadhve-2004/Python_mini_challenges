def parse_number_list(text):
    """Convert comma-separated input into a list of numbers."""
    try:
        return [float(item.strip()) for item in text.split(",") if item.strip()]
    except ValueError as error:
        raise ValueError("Enter numbers separated by commas, for example: 4, 2, 9.") from error


def largest_smallest(numbers):
    if not numbers:
        raise ValueError("Please enter at least one number.")
    largest = numbers[0]
    smallest = numbers[0]
    for number in numbers:
        if number > largest:
            largest = number
        if number < smallest:
            smallest = number
    return {"Largest": largest, "Smallest": smallest}


def remove_duplicates(items):
    """Remove duplicates while preserving the original order."""
    unique_items = []
    for item in items:
        if item not in unique_items:
            unique_items.append(item)
    return unique_items


def bubble_sort(numbers):
    """Sort numbers using bubble sort, without the built-in sort method."""
    sorted_numbers = numbers.copy()
    for outer_index in range(len(sorted_numbers)):
        for inner_index in range(0, len(sorted_numbers) - outer_index - 1):
            if sorted_numbers[inner_index] > sorted_numbers[inner_index + 1]:
                sorted_numbers[inner_index], sorted_numbers[inner_index + 1] = (
                    sorted_numbers[inner_index + 1], sorted_numbers[inner_index]
                )
    return sorted_numbers


def common_elements(first_list, second_list):
    common = []
    for item in first_list:
        if item in second_list and item not in common:
            common.append(item)
    return common


def count_even_odd(numbers):
    even_count = 0
    odd_count = 0
    for number in numbers:
        if number % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return {"Even": even_count, "Odd": odd_count}
