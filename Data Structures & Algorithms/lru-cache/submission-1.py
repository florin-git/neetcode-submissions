class DoubleLinkedListNode:
    def __init__(self, key: int, val: int, prev = None, nxt = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt


class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.start = DoubleLinkedListNode(-1, -1)
        self.end = DoubleLinkedListNode(-1, -1, prev=self.start)
        self.start.nxt = self.end
        self.key_map = {}
        

    def get(self, key: int) -> int:
        if key not in self.key_map:
            return -1

        node = self.key_map[key]
        self._use_node(node)
        
        return node.val

    def _use_node(self, node):
        # remove node from list
        self._remove_node(node)

        # append node to list
        self._append_node(node)

    def _remove_node(self, node):
        prev, nxt = node.prev, node.nxt

        prev.nxt = nxt
        nxt.prev = prev

    
    def _append_node(self, node):

        # prev = self.end.prev
        # nxt = self.end

        # prev.nxt = node
        # nxt.prev = node

        # node.nxt = nxt
        # node.prev = prev

        last_node = self.end.prev
        last_node.nxt = node
        node.prev = last_node
        node.nxt = self.end
        self.end.prev = node


    # def put(self, key: int, value: int) -> None:
        
    #     if key in self.key_map:
    #         node = self.key_map[key]
    #         self._remove_node(node)

    #     node = DoubleLinkedListNode(key, value)
    #     self.key_map[key] = node
    #     self._append_node(node)

    #     if len(self.key_map) > self.cap:
    #         # remove LRU
    #         lru = self.start.nxt
    #         self._remove_node(lru)
    #         del self.key_map[lru.key]

    def put(self, key: int, value: int) -> None:
        if key in self.key_map:
            node = self.key_map[key]
            node.val = value
            self._use_node(node)
            return

        # node not in cache
        if len(self.key_map) == self.cap: # cache is full
            # remove least recently used
            del self.key_map[self.start.nxt.key]
            self._remove_node(self.start.nxt)

        # append new node
        node = DoubleLinkedListNode(key, value)
        self._append_node(node)
        self.key_map[key] = node



        
