from collections import defaultdict

def rank_asset_classes(holdings):
  tmp_dd = defaultdict(int)
  for h in holdings:
    tmp_dd[h["asset_class"]] += h["market_value"]
  
  out_d = dict(sorted(tmp_dd.items(), key = lambda x:(-x[1], x[0])))
  
  return dict(zip(out_d.keys(), range(1, len(out_d) + 1)))
