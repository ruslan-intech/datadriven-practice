from collections import defaultdict 

def count_key_occurrences(records, key):
  out = defaultdict(int)
  
  for r in records:
    val = r.get(key)
    if val is not None:
      out[val] += 1
      
  return out
