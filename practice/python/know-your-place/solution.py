def sort_by_value(d: dict) -> list:

  return sorted(d.items(), key = lambda x:(-x[1], x[0]))
