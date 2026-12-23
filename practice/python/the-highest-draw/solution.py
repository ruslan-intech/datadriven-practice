def largest_arrangement(card):
  if not card:
    return 0
  
  return int(''.join(sorted(card, reverse = True)))
