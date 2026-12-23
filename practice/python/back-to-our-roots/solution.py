def prefix_based_word_replacement(roots: list[str], sentence: str):
  snt = sentence.split()
  out = []
  for s in snt:
    for r in roots:
      if r == s[:len(r)]:
        item = r
        break
    else:
      item = s
    out.append(item)
      
  return ' '.join(out)
