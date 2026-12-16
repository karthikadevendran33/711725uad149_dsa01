def contains_duplicate(nums):
    seen = set()

    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    # Brute force: compare every pair of items          -> O(n²)
    # Better: remember the numbers you have seen in a set -> O(n)
    return False


print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))
