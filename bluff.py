def count_occurrences(nums, target):
    low = 0
    high = len(nums) - 1
    first = -1
    last = -1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            first = mid
            high = mid - 1
        elif nums[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            last = mid
            low = mid + 1
        elif nums[mid] > target:
            high = mid - 1
        else:
            low = mid + 1

    if first == -1:
        return 0

    return last - first + 1


print(count_occurrences([1, 2, 2, 2, 3, 4], 2))  # 3
print(count_occurrences([1, 1, 1, 1, 2, 3], 1))  # 4
print(count_occurrences([1, 2, 3, 4, 4, 4], 4))  # 3
print(count_occurrences([1, 2, 3, 4, 5], 3))  # 1
print(count_occurrences([1, 2, 3, 4, 5], 8))  # 0
print(count_occurrences([5, 5, 5, 5], 5))  # 4
print(count_occurrences([], 5))  # 0
