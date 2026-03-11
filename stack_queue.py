#!/usr/bin/env python3
"""stack_queue — Stack, Queue, Deque from scratch (no collections). Zero deps."""

class Stack:
    def __init__(self):
        self._data = []
    def push(self, val): self._data.append(val)
    def pop(self):
        if not self._data: raise IndexError("empty")
        return self._data.pop()
    def peek(self): return self._data[-1] if self._data else None
    def __len__(self): return len(self._data)
    def __repr__(self): return f"Stack({self._data})"

class Queue:
    def __init__(self):
        self._in, self._out = [], []
    def enqueue(self, val): self._in.append(val)
    def dequeue(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())
        if not self._out: raise IndexError("empty")
        return self._out.pop()
    def __len__(self): return len(self._in) + len(self._out)
    def __repr__(self): return f"Queue(size={len(self)})"

class MinStack:
    """Stack with O(1) get_min."""
    def __init__(self):
        self._data, self._mins = [], []
    def push(self, val):
        self._data.append(val)
        self._mins.append(min(val, self._mins[-1]) if self._mins else val)
    def pop(self):
        self._mins.pop()
        return self._data.pop()
    def get_min(self): return self._mins[-1] if self._mins else None
    def __len__(self): return len(self._data)

def main():
    s = Stack()
    for x in [1,2,3]: s.push(x)
    print(f"Stack: {s}, pop={s.pop()}, peek={s.peek()}")

    q = Queue()
    for x in [1,2,3]: q.enqueue(x)
    print(f"Queue: {q}, dequeue={q.dequeue()}, {q.dequeue()}")

    ms = MinStack()
    for x in [5,2,8,1,3]:
        ms.push(x)
        print(f"  MinStack push({x}), min={ms.get_min()}")
    ms.pop(); ms.pop()
    print(f"  After 2 pops, min={ms.get_min()}")

if __name__ == "__main__":
    main()
