class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.kv = OrderedDict()
        

    def get(self, key: int) -> int:
        if key not in self.kv:
            return -1
        self.kv.move_to_end(key)
        return self.kv[key]

    def put(self, key: int, value: int) -> None:
        if key in self.kv:
            self.kv.move_to_end(key)
        self.kv[key] = value

        if len(self.kv) > self.capacity:
            self.kv.popitem(last=False)



    
        
