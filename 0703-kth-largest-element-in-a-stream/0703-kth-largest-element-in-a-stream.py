class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = []

        # Maintain a Min-Heap containing only K largest elements
        for num in nums:
            heapq.heappush(self.heap, num)

            # Remove smallest element if heap size exceeds K
            if len(self.heap) > self.k:
                heapq.heappop(self.heap)
        

    def add(self, val: int) -> int:
        # Add new value to the Min-Heap
        heapq.heappush(self.heap, val)

        # Keep heap size limited to K
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)

        # Root contains the Kth largest element
        return self.heap[0]
        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)