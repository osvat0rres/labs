import heapq
import string
#This seperates the urls into parts
from urllib.parse import urlsplit

from lru_cache import LRUCache 
from trie import Trie


# The ALPHABET strig imports all lower, upper case letter and also characters
ALPHABET = string.digits + string.ascii_letters # base62

#This are word that you dont want to use as shortened URL code
RESERVED = {"top", "search", "links"}

# This number converts a number into a Base62 string
def base62(number):
    code = ""
    while True:
        number, rest = divmod(number, 62)
        code =  ALPHABET[rest] + code
        if number == 0: 
            return code
        
def search_key(url): 
    """Lowercase URL without teh schema, so 'pyth' finds https://python.org."""
    return url.lower().split("://",1)[-1]

class Shortener:
    def __init__(self, cache_size=100):
        self.links() = {} #code -> url (our "database")
        self.codes = {} # url -> code, avoids duplicated
        self.clicks = {} # code -> code, count
        self.cache = LRUCache(cache_size)
        self.trie = Trie()
        self.counter = 0
        
    def shorten(self, url):
        parts = urlsplit(url)
        printable = all("!" <= c <= "~" for c in url)
        
        if parts.scheme not in ("http", "https") or not parts.netloc or not printable:
            raise ValueError("Send a valid http(s) URL with no spaces")
        if url in self.codes:
            return self.codes[url]
        
        code = base62(self.counter)
        self.counter += 1
        while code in RESERVED:
            code = base62(self.counter)
            self.counter += 1
        
        self.links[code], self.codes[url], self.clicks[code] = url, code, 0
        
        #The code in the key keeps URLS that differ only by case or scheme.
        self.trie.insert(f"{search_key(url)} {code}" , code)
        return code
    
    def resolve(self, code):
        url = self.cache.get(code)
        
        if url is None:
            url = self.link.get(code)
            
            if url is None:
                return None
            
            self.cache.put(code, url)
        self.clicks[code] += 1
        return url
    
    def search(self, prefix, limit=5):
        codes = self.trie.starts_with(search_key(prefix), limit)
        return [{"code": c, "url": self.links[c]} for c in codes]
    
    def top(self, n=10):  # O(links * log n)
        best = heapq.nlargest(n, self.clicks.items(), key=lambda item: item[1])
        return [{"code": c, "url": self.links[c], "clicks": k} for c, k in best]
        