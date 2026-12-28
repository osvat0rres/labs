import heapq
import string
from urllib.parse import urlsplit

from lru_cache import LRUCache 
from trie import Trie

ALPHABET = string.digits + string.ascii_letters + string.ascii_uppercase # base62
RESERVED = {"top", "search", "links"}

# This number converts a number into a Base62 string
def base64(number):
    code = ""
    while True:
        number, rest = divmod(number, 62)
        code =  ALPHABET[rest] + code
        if number == 0: 
            return code