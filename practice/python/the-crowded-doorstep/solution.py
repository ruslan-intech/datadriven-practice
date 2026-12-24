from collections import Counter

def top_destination(shipments):
  cities = []
  for v in shipments.values():
    cities +=v
  
  if cities == []:
    return None
  
  cities_dict = dict(Counter(cities))
  out = sorted(cities_dict.items(), key = lambda x:(-x[1], x[0]))
        
  return out[0][0]
