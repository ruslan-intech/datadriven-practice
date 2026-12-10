from math import floor

def quantile_calculator(data: list[float], percentile: float):
  data.sort()
  n = len(data)
  
  rank = (n - 1) * percentile / 100
  int_rank = floor(rank)
  fract_rank = rank - int_rank
  
  if int_rank == n - 1:
    return data[int_rank]
  else:
    return data[int_rank] + fract_rank * (data[int_rank+1] - data[int_rank])
