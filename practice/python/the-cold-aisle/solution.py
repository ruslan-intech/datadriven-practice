def nth_highest_level(readings, n):
  un = list(set(readings))
  if readings == [] or n > len(un):
    return None
  
  return sorted(un, reverse = True)[n-1]
