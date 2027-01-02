def count_under_limit(amounts, limit):
  if amounts == []:
    return 0
  
  amounts.sort()
  sum_amnts = 0
  i = 0
  
  for a in amounts:
    sum_amnts += a
    if  sum_amnts >= limit:
      break
    i += 1
          
  return i
