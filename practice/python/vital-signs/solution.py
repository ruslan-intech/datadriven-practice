def final_health(initial_health, changes):
  out = initial_health
  for c in changes:
    out += c
    out = max(min(100, out), 0)
     
  return out
