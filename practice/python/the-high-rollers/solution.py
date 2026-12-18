from collections import defaultdict
from math import floor

def top_bettors(bets: list[dict], threshold: float) -> list[str]:
  
  bets_aggr = defaultdict(int)
  for b in bets:  
    bets_aggr[b['user']] += b['amount']

  if len(bets_aggr) < 2:
    return []

  aggr_list = sorted(bets_aggr.items(), key = lambda x:(x[1], x[0]))
  n = len(aggr_list)
  
  rank = threshold/100 * (n - 1)
  int_rank = floor(rank)
  fract_rank = rank - int_rank
  
  if int_rank == n - 1:
    return []
  
  quantile = (
    aggr_list[int_rank][1] + 
    fract_rank * (aggr_list[int_rank+1][1] - aggr_list[int_rank][1])
  )
  
  out = []
  
  for name, quant in aggr_list:
    if quant > quantile:
      out.append(name)
  
  return sorted(out)
