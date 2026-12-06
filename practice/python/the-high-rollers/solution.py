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
  
  int_rank = floor(rank)
  fract_rank = rank - int_rank
  
  if int_rank + 1 == n:
    cutoff = aggr_bets[int_rank][1]
  else:
    cutoff = aggr_bets[int_rank][1] + fract_rank *(aggr_bets[int_rank + 1][1] - aggr_bets[int_rank][1])
  
  out = []
  for i in range(len(aggr_bets)):
    if aggr_bets[i][1] > cutoff:
      out.append(aggr_bets[i][0])
   
  return sorted(out)
