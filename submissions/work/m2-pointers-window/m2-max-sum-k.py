def max_sum_subarray(nums, k):
  window_sum = sum(nums[:k])
  best_sum = window_sum
  for i in range(k,len(nums)):
    window_sum = window_sum + nums[i] - nums[i - k]
    best_sum = max(best_sum, window_sum)
  return best_sum


print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
print(max_sum_subarray([2, 3, 4, 1, 5], 2))
