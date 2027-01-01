from collections import Counter

def is_rotation(pattern, other):
  if len(pattern) != len(other):
    return False
   
  return other in (pattern + pattern)
