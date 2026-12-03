def transpose(grid):
  if not grid:
    return grid
  
  out = []
  
  for i in range(len(grid[0])):
    tmp = []
    for j in range(len(grid)):
      tmp.append(grid[j][i])
    out.append(tmp)
  
  return out
