'''LRU cache with expiry: hash map + doubly linked list'''

import time

'''
This class represents a node that one items is store in cache.
Each node stores five  different things
'''
class Node:
    def __init__(self,key=None, value=None,expires=0.0):
        self.key = key
        self.value = value
        self.expires = expires
        self.prev = self.next = None

class LRUCache:
    
    # This initualizes the linked list with all the thing stores
    def __init__(self, capacity=100, ttl=300, clock=time.monotonic):
        if capacity < 1:
            raise ValueError("capacity must be at leats 1")
        self.capacity = capacity 
        self.ttl = ttl
        self.clock = clock
        self.map = {}
        self.head = Node()
        self.tail = Node()
        
        self.head.next = self.tail
        self.tail.prev = self.head
    
    # Remove a node from the linked list
    def _remove(self,node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    # Adds to the linked list
    def _add_front(self, node):
        node.prev = self.head
        node.next= self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    
    # This retrives an item from the cache
    def get(self, key):  # O(1)
        node = self.map.get(key)
        if node is None:
            return None
        self._remove(node)
        if self.clock() >= node.expires:
            del self.map[key]
            return None
        self._add_front(node)
        return node.value
    
    # Added information to the cache
    def put(self, key, value):  # O(1)
        if key in self.map:
            self._remove(self.map.pop(key))
        elif len(self.map) >= self.capacity:
            oldest = self.tail.prev
            self._remove(oldest)
            del self.map[oldest.key]
        node = Node(key, value, self.clock() + self.ttl)
        self.map[key] = node
        self._add_front(node)
                  
        
    