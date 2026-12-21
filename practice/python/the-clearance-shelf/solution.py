def checkout_total(prices):
  n = len(prices)
  
  full_price = []
  total = 0
  stack = []
  for i in range(n-1, -1, -1):
    while stack and prices[stack[-1]] > prices[i]:
      stack.pop()
    if stack:
      total += prices[i] - prices[stack[-1]]
    else:
      total += prices[i]
      full_price.append(i)
    stack.append(i)
    
  return {"total": total, "full_price": sorted(full_price)}
