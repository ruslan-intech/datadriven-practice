from collections import defaultdict
def top_bettors(bets: list[dict], threshold: float) -> list[str]:
  if bets == []:
    return []
  bets_aggr_dict = defaultdict(int)
  for b in bets:
    bets_aggr_dict[b["user"]] += b["amount"]
    
  bets_aggr_dict = sorted(bets_aggr_dict.items(), key = lambda x:(x[1], x[0]))
  n = len(bets_aggr_dict)
  index = (threshold / 100) * (n - 1)
  lower_idx = int(index)
  upper_idx = min(lower_idx + 1, n - 1)
  weight = index - lower_idx

  perc = bets_aggr_dict[lower_idx][1] * (1 - weight) + bets_aggr_dict[upper_idx][1] * weight
  out = []
  for u, a in bets_aggr_dict:
    if a > perc:
      out.append(u)

  return sorted(out)
