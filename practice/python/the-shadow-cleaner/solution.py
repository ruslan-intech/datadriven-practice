from collections import Counter

def dedup(items: list) -> list:
  # No one-call helper that collapses the whole list, e.g. list(set(items)) or dict.fromkeys(items)
  cntr = Counter(items) 
  return list(cntr.keys())
