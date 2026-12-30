"Unit test file using Unittest framework"

import  unittest

from lru_cache import LRUCache
from rate_limiter import RateLimiter 
from shortener import Shortener, base62


"""
    This class creates a fake clock. Normally, python uses the system time, but 
    waiting for real time and rate limiting will be inconvenient.
"""
class Clock:
    now = 0
    
    def __call__(self):
        return self.now
    
class GatawayTest(unittest.TestCase):
    '''
    This fuction creates a cache that can hold 2. You add two cache and test wheater 
    a is in the cache. We place a third cache but the is full, se we romove recently used.
    '''
    def test_lru_evicts_least_recent(self):
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")
        cache.put("c",3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"),1)
    
    # Testing TTL, creates a clock, with a ttl of 10, added an item and checks experation
    def test_lru_expires(self):
        clock = Clock()
        cache = LRUCache(2, ttl=10, clock=clock)
        cache.put("a",1)
        clock.now = 10
        self.assertIsNone(cache.get("a"))
    
    # Creates a rate limit by creating a limit of 2 per user with a time of 60 second
    # Creates 3 requets, wuth the expected result of True, True, False
    def test_rate_imit_resets(self):
        clock = Clock()
        limiter = RateLimiter(limit=2, window=60, clock=clock)
        self.assertEqual([limiter.allow("u") for _ in range(3)], [True, True, False])
        clock.now = 60
        self.assertTrue(limiter.allow("u"))
        
    '''
        This check several URL shortener feature
        1. creates the application
        2. it has to shorten ulrs with a dupllicate to test
    '''
    
    def test_shorten_search_and_top(self):
        app = Shortener()
        a = app.shorten("https://python.org")
        b = app.shorten("https://pypi.org")
        self.assertEqual(a, app.shorten("https://python.org"))
        app.resolve(b)
        self.assertEqual(app.top(1)[0]["code"], b)
        self.assertEqual(len(app.search("py")), 2)
        self.assertEqual(app.search("pyth")[0]["code"], a)          
    
    # This test checks whether the URL shortener rejects invalid URLs.
    def test_invalid_input(self):
        for bad in ("hello", "ftp://x.com", "https://a.com/\r\nX: 1"):
            with self.assertRaises(ValueError):
                Shortener().shorten(bad)
    
    # Test base62 function
    def test_bases62(self):
        self.assertEqual((base62(0), base62(61), base62(62)), ("0","z","10"))

if __name__ == "__main__":
    unittest.main()   