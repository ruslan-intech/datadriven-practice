def flat_map_one_level(items: list) -> list[int]:
  out = []
  for i in items:
    if type(i) == int:
      out.append(i)
    elif type(i) == list:
      out += i

  return out
