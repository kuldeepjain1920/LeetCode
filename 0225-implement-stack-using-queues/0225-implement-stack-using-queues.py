class MyStack:

    def __init__(self):
        self._q: deque[int] = deque()
        

    def push(self, x: int) -> None:
        self._q.append(x)
        # Rotate the older elements behind x so x moves to the front (LIFO top).
        for _ in range(len(self._q) - 1):
            self._q.append(self._q.popleft())
        

    def pop(self) -> int:
        if self.empty():
            raise IndexError("pop from empty stack")
        return self._q.popleft()

    def top(self) -> int:
        if self.empty():
            raise IndexError("top from empty stack")
        # Dequeue and re-rotate once to inspect the front without losing queue order.
        front = self._q.popleft()
        self._q.append(front)
        for _ in range(len(self._q) - 1):
            self._q.append(self._q.popleft())
        return front
        

    def empty(self) -> bool:
        return len(self._q) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()