""" Prefix tree used for autocomplete """

class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, key, value): # 0(len(key))
        node = self.root
        for char in key:
            node = node.children.setdefault(char, TrieNode())
        node.value = value
    
    def starts_with(self, prefix, limit=5):
        node = self.root
        for char in prefix:
            node = node.children.get(char)
            if node is None:
                return []
        
        results, stack = [], [node] #Iterative DFS
        while stack and len(results) < limit:
            node = stack.pop()
            if node.value is not None:
                results.append(node.value)
            for char in sorted(node.children, reverse=True):
                stack.append(node.children[char])
        return results