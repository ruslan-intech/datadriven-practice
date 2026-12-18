def portfolio_profit_calculator(prices: dict[str, float], purchases: list[list]):
  final_price = prices[max(prices)]
  income = 0
  for dat, price in purchases:
    income += ((final_price - prices[dat]) * price)
  
  return income 
