'''
Sliding window rate limiter: one queue of timestamps per user.

'''

import time
from collections import defaultdict, deque

class RateLimiter:
    def __init__(self, limit=20, window=60, clock=time.monotonic):
        self.limit = limit
        self.window = window
        self.clock = clock
        self.hits = defaultdict(deque)
        
    def allow(self, user):
        now, queue = self.clock(), self.hits[user]
        
        while queue and now - queue[0] >= self.window:
            queue.popleft()
            
        if len(queue) >= self.limit:
            return False
        queue.append(now)
        return True