def highest_common_factor(first, second):
  first = abs(first)
  second = abs(second)
  while second != 0:
     first, second = second, first % second  
  return first
