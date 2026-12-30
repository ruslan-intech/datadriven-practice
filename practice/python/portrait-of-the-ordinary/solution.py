from statistics import median, mean, multimode

def summarize_numbers(nums):
  if nums == []:
    mean_, median_, modes_ = None, None, []
  else:
    mean_ = mean(nums)
    median_ = median(nums)
    modes_ = sorted(multimode(nums))
  
  return {"mean":mean_,"median":median_,"modes":modes_}
