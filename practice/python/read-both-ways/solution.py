import re

def is_palindrome(s: str) -> bool:
  s_cleaned = ''.join([x for x in s.lower() if x.isalnum()])
  
  if not s_cleaned:
    return False   

  left, right = 0, len(s_cleaned) - 1
  while left < right:
    if s_cleaned[left] != s_cleaned[right]:
      return False
  
    left += 1
    right -= 1
  
  return True

def find_palindromes(tokens):
  out = []
  for t in tokens:
    is_pal = is_palindrome(t)
    if is_pal:
      out.append(t)
  return out
