def longest_span(adjustments, target):
  n = len(adjustments) 
  pref = [0] * (n + 1)
  for k, x in enumerate(adjustments):
    pref[k + 1] = pref[k] + x
    
  best = 0
  for j in range(1, n + 1):
    for i in range(j):
      if pref[j] - pref[i] == target:
        best = max(best, j -i)
  return best
