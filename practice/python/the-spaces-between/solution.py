def kth_missing(ids, k):
  missed_nums = 0
  prev_pos = 0
  n = len(ids)
  for i in range(1, n):
    missed_nums += (ids[i] - ids[prev_pos] - 1)
    if missed_nums >= k:
      diff = missed_nums - k
      return ids[i] - diff - 1
    
    prev_pos = i
    
  diff = k - missed_nums
  return ids[prev_pos] + diff
  
