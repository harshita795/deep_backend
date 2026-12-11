# Sorting Algorithms

class Product:
    def __init__(self, name: str, rating: float):
        self.name = name
        self.rating = rating

    def __repr__(self) -> str:
        return f"{self.name}: {self.rating}"


def get_rating(product: Product) -> float:
    return product.rating


def sort_products(products: list[Product]) -> list[Product]:
    return sorted(products, key=get_rating)


products = [
    Product("Laptop", 4.5),
    Product("Keyboard", 3.8),
    Product("Mouse", 4.2)
]

print(sort_products(products))

#! Bubble Sort: Sorts a list by repeatedly comparing and swapping adjacent elements.

def bubble_sort(delivery_times: list[int]) -> list[int]:
    if not delivery_times:
        return []

    end = len(delivery_times)

    while end > 1:
        swapped = False

        for i in range(1, end):
            # Compare adjacent values and swap them if they are out of order.
            if delivery_times[i - 1] > delivery_times[i]:
                delivery_times[i - 1], delivery_times[i] = (
                    delivery_times[i],
                    delivery_times[i - 1]
                )
                swapped = True

        if not swapped:
            break

        end -= 1

    return delivery_times


times = [45, 20, 60, 15, 35]
print(bubble_sort(times))


#! Merge Sort
# A recursive divide-and-conquer sorting algorithm.

def merge_sort(nums: list[int]) -> list[int]:
    # Base case: a list with 0 or 1 elements is already sorted.
    if len(nums) < 2:
        return nums

    # Divide the list into two halves.
    mid = len(nums) // 2
    first = nums[:mid]
    second = nums[mid:]

    # Recursively sort both halves.
    sorted_left = merge_sort(first)
    sorted_right = merge_sort(second)

    # Merge the two sorted halves.
    return merge(sorted_left, sorted_right)


def merge(first: list[int], second: list[int]) -> list[int]:
    # Combine two sorted lists into one sorted list.
    final_list = []
    i = 0
    j = 0

    # Compare elements until one list is exhausted.
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            final_list.append(first[i])
            i += 1
        else:
            final_list.append(second[j])
            j += 1

    # Add any remaining elements.
    final_list.extend(first[i:])
    final_list.extend(second[j:])

    return final_list


# Example usage
numbers = [38, 12, 45, 7, 23, 19, 4, 31]

print("Original list:", numbers)
print("Sorted list:", merge_sort(numbers))

# Additional examples
print(merge_sort([9, 3, 6, 2, 8, 1]))
print(merge_sort([5, 5, 2, 2, 9]))
print(merge_sort([]))
print(merge_sort([42]))


#! Insertion Sort
# Builds a sorted portion of the list by moving each element
# into its correct position, one element at a time.

def insertion_sort(nums: list[int]) -> list[int]:
    # Start from the second element.
    for i in range(1, len(nums)):
        j = i

        # Move the current element left while previous elements are greater.
        while j > 0 and nums[j - 1] > nums[j]:
            nums[j - 1], nums[j] = nums[j], nums[j - 1]
            j -= 1

    return nums


numbers = [8, 4, 6, 2, 9, 1, 5]

print("Original list:", numbers)
print("Sorted list:", insertion_sort(numbers))

#! Quick Sort

def quick_sort(nums: list[int], low: int, high: int) -> None:
    if low < high:
        middle = partition(nums, low, high)
        quick_sort(nums, low, middle - 1)
        quick_sort(nums, middle + 1, high)


def partition(nums: list[int], low: int, high: int) -> int:
    pivot = nums[high]
    i = low - 1

    for j in range(low, high):
        if nums[j] < pivot:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]

    nums[i + 1], nums[high] = nums[high], nums[i + 1]
    return i + 1

numbers = [38, 12, 45, 7, 23, 19, 4, 31]

quick_sort(numbers, 0, len(numbers) - 1)
print(numbers)

#! Selection Sort

def selection_sort(nums: list[int]) -> list[int]:
    for i in range(len(nums)):
        smallest_idx = i

        for j in range(i + 1, len(nums)):
            if nums[j] < nums[smallest_idx]:
                smallest_idx = j

        nums[i], nums[smallest_idx] = nums[smallest_idx], nums[i]

    return nums


numbers = [64, 25, 12, 22, 11]
print(selection_sort(numbers))