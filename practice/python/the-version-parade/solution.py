from collections import defaultdict

def the_version_parade(versions: list[str]):
  dd = {}
  dc = defaultdict(int)
  for v in versions:
    v_ = int(v.replace('.', ''))
    dd[v] = v_
    dc[v] += 1
    
  out = dict(sorted(dd.items(), key = lambda x:(x[1], x[0])))

  result = []
  for k in out.keys():
    for t in range(dc[k]):
      result.append(k)
      
  return result
