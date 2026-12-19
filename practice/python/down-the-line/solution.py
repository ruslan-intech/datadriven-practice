def rotate_list(consumers, shift):
  n = len(consumers)

  if not (shift and n) :
    return consumers
  
  rest = shift % n
  head = consumers[:-rest]
  tail = consumers[-rest:]
  return tail + head
