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

