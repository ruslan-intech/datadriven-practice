from collections import defaultdict

def most_frequent_review(store_reviews: dict[str, list[str]]) -> str:
  value = defaultdict(int)
  for v in store_reviews.values():
    val = set(v)
    for v_ in list(val):
      value[v_] += 1
  
  out = sorted(value.items(), key = lambda x:(-x[1], x[0]))
  return out[0][0] 
