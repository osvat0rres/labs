""" Prefix tree used for autocomplete """


# This represenst one node in the tree
class TrieNode:
    def __init__(self):
        # The dictionary stores connections to other nodes
        self.children = {}
        # This stores the value associated with a completed key
        self.value = None
        
class Trie:
    
    # This is the root of the tree, what ever value is store in the TrieNode, that will be the root node
    def __init__(self):
        self.root = TrieNode()
    
    # this method inserts a string into the Trie 
    def insert(self, key, value): # 0(len(key))
        node = self.root
        '''
        The loop goes through every character and stores it. The setdefault() is 
        a python dictionary method that does two things:
        1. if the key exits, returns its existing value
        2. if the key doesn't exits, it inserts that value and returns the same value.
        '''
        for char in key:
            node = node.children.setdefault(char, TrieNode())
        node.value = value
    
    # This method searches the trie for strings that begin with a specific prefix
    def starts_with(self, prefix, limit=5):
        # This travels the trie, it starts at the root and goes to every character
        node = self.root
        for char in prefix:
            node = node.children.get(char)
            if node is None:
                return []
        
        results, stack = [], [node] 
        
        # Iterates DFS
        while stack and len(results) < limit:
            '''
             The program deletes the most recent removed nodes which allows to explore  
             one branch deeply before moving to another branch
            '''
            node = stack.pop()
            if node.value is not None:
                results.append(node.value)
            for char in sorted(node.children, reverse=True):
                stack.append(node.children[char])
        return results