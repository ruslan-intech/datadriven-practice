import re

def final_position(program):
  p_upd = program.replace('UP ', '').replace('DOWN ', '-').split('\n')
  return sum([int(re.sub(r'[ ]+', '', p)) for p in p_upd if p.strip() != ''])
