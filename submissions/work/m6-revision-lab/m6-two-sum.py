def two_sum(nums, target):
    seen = {}
    for j, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], j]
        seen[num] = j
    return []


print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))