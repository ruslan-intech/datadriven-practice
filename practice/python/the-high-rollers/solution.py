from collections import defaultdict
from math import floor

def top_bettors(bets: list[dict], threshold: float) -> list[str]:
  if not bets:
    return []
    
  aggr_bets = defaultdict(int)
  for b in bets:
    aggr_bets[b["user"]] += b["amount"]  

  aggr_bets = sorted(
      aggr_bets.items(), 
      key = lambda x:(x[1], x[0])
    )
    
  n = len(aggr_bets)
  
  rank = threshold * (n-1) / 100
  
  floor_rank = floor(rank)
  fractional_rank = rank - floor_rank
  
  if floor_rank == n-1:
    cut_off = aggr_bets[floor_rank][1]
  else:
    cut_off = aggr_bets[floor_rank][1] + fractional_rank * (aggr_bets[floor_rank+1][1] - aggr_bets[floor_rank][1])
  
  out = []
  
  for i in range(n):
    if aggr_bets[i][1] > cut_off:
      out.append(aggr_bets[i][0])
      
  return sorted(out)
