import heapq

def sort_ascending(nums):
  heapq.heapify(nums)
    
  return [heapq.heappop(nums) for _ in range(len(nums))]
