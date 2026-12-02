def find_fare_pair(fares, target):
  store = {}
  for i, first in enumerate(fares):
    second = target - first
    if second in store:
      return [store[second], i]

    if first not in store:
      store[first] = i
        
  return None
