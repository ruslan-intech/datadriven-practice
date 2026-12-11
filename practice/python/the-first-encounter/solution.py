def string_to_number_mapping(s: str) -> dict:
  out = {}
  for i, n in enumerate(s):
    if n not in out:
      out[n] = i

  return out
