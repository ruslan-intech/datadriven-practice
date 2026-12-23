def prefix_sum(nums):
  sums = []
  sums_x = 0
  for x in nums:
    sums_x += x
    sums.append(sums_x)

  return sums
