def nth_highest_key(n: int, data: dict[str, int]) -> str:
  sorted_list = sorted(data.items(), key = lambda x:(-x[1], x[0]))
  if (n - 1) < len(sorted_list):
    return sorted_list[n-1][0] 
  else:
    return None
