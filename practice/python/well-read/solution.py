from collections import defaultdict

def max_reading_points(books):
  tmp = defaultdict(int)
  for k, v in books.items():
    tmp[v['category']] =  max(tmp[v['category']], v['points'])
  
  lst_tmp = list(tmp.items())
  if len(lst_tmp) < 3:  
    return 0  
  
  lst_tmp.sort(key = lambda x:(-x[1]))
  return sum(x[1] for x in lst_tmp[:3])
