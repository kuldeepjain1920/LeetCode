class MyHashSet:

    def __init__(self):
        self.size = 1000
        self.table = [None] * self.size

    # Hash function
    def hash_function(self, key):
        return key % self.size
        

    def add(self, key: int) -> None:

        index = self.hash_function(key)

        if self.table[index] is None:
            self.table[index] = []

        # Avoid duplicate keys
        if key not in self.table[index]:
            self.table[index].append(key)
        

    def remove(self, key: int) -> None:

        index = self.hash_function(key)

        if self.table[index] is None:
            return

        if key in self.table[index]:
            self.table[index].remove(key)
        

    def contains(self, key: int) -> bool:
        index = self.hash_function(key)

        if self.table[index] is None:
            return False

        return key in self.table[index]
        
# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)