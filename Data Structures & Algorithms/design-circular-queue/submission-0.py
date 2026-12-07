class Node:
    def __init__(self, val: int, nxt: int = None):
        self.val = val
        self.next = nxt

class MyCircularQueue:

    def __init__(self, k: int):
        self.k = k
        self.n = 0
        
    def enQueue(self, value: int) -> bool:
        if self.n < self.k:
            if self.n == 0:
                self.head = Node(value)
                self.tail = self.head
            else:
                newNode = Node(value)
                self.tail.next = newNode
                self.tail = newNode

            self.n += 1
            return True
        else:
            return False

    def deQueue(self) -> bool:
        if self.n > 0:
            self.head = self.head.next
            self.n -= 1
            return True
        else: 
            return False

    def Front(self) -> int:
        return self.head.val if self.n > 0 else -1

    def Rear(self) -> int:
        return self.tail.val if self.n > 0 else -1

    def isEmpty(self) -> bool:
        return True if self.n == 0 else False

    def isFull(self) -> bool:
        return True if self.n == self.k else False


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()