from collections import defaultdict, deque

class RateLimiter:
  def __init__(self, max_calls: int, period_seconds: float):
    self.max_calls = max_calls
    self.period_seconds = period_seconds
    self.calls = defaultdict(deque) # user_id : deque пропущенных тайстемпов
        
  def allow(self, user_id: str, now: float) -> bool:
    q = self.calls[user_id]
    while q and q[0]<= now - self.period_seconds:
      item = q.popleft()

    if len(q) < self.max_calls:
      q.append(now)
      return True
    
    return False
      
def RateLimiter_driver(label, max_calls, period_seconds, calls):
  rl = RateLimiter(max_calls, period_seconds)
  out = []
  for user_id, now in calls:
    out.append(rl.allow(user_id, now))
    
  return out
