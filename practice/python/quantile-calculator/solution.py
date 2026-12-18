import math

def quantile_calculator(data: list[float], percentile: float):
  sorted_data = sorted(data)
  n = len(sorted_data)
  
  pos = percentile / 100 * (n - 1)
  int_pos = math.floor(pos)
  fract_pos = pos - int_pos
  
  if int_pos == (n-1):
    return sorted_data[int_pos]
  
  return sorted_data[int_pos] + fract_pos * (sorted_data[int_pos+1] - sorted_data[int_pos])
