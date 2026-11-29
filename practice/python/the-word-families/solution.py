from collections import defaultdict

def anagram_groups(words: list) -> list:
  grouped_dict = defaultdict(list)
  for w in words:
    tmp = ''.join(sorted(w))
    grouped_dict[tmp].append(w)

  out = [sorted(v) for k, v in grouped_dict.items()]
  return sorted(out)
