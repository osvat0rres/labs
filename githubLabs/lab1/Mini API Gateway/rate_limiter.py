'''
Sliding window rate limiter: one queue of timestamps per user.
This is a rate limiter to control how many request a user can send
with in a specific period of time.
'''

import time
from collections import defaultdict, deque

class RateLimiter:
    # Monotinic returns a clock that continuously increases
    def __init__(self, limit=20, window=60, clock=time.monotonic):
        self.limit = limit
        self.window = window
        self.clock = clock
        # This creates a sepate queue of timestamps for every user
        self.hits = defaultdict(deque)
        
    def allow(self, user):
        # This gets the current timestamp and gets that specific user's history
        now, queue = self.clock(), self.hits[user]
        
        # This removes expired requets
        while queue and now - queue[0] >= self.window:
            queue.popleft()
        
        # Checks the requets limit     
        if len(queue) >= self.limit:
            return False
        queue.append(now)
        return True