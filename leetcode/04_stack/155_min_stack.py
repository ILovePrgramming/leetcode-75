"""
================================================================
LeetCode #155 — Min Stack (Medium)
Category: Stack
================================================================
PROBLEM: Stack with push, pop, top, getMin — all O(1).
INTUITION: Store (value, current_min) pairs. Each entry remembers the min at that point.
COMPLEXITY: Time O(1) all ops, Space O(n)
================================================================
"""
class MinStack:
    def __init__(self):
        self.stack = []
    def push(self, val):
        cur_min = min(val, self.stack[-1][1] if self.stack else val)
        self.stack.append((val, cur_min))
    def pop(self):
        self.stack.pop()
    def top(self):
        return self.stack[-1][0]
    def getMin(self):
        return self.stack[-1][1]

if __name__ == "__main__":
    ms = MinStack()
    ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.getMin() == -3
    ms.pop()
    assert ms.top() == 0
    assert ms.getMin() == -2
    print("✓ All tests passed")
