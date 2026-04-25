"""
================================================================
LeetCode #20 — Valid Parentheses (Easy)
Category: Stack
================================================================
PROBLEM: Given string of brackets, check if valid.
INTUITION: Stack matches nested structure. Push opens, pop on close.
APPROACH: Map close→open. Push opens. On close, check stack top.
COMPLEXITY: Time O(n), Space O(n)
================================================================
"""
def is_valid(s):
    stack = []
    match = {')':'(', ']':'[', '}':'{'}
    for c in s:
        if c in match:
            if not stack or stack[-1] != match[c]:
                return False
            stack.pop()
        else:
            stack.append(c)
    return len(stack) == 0

if __name__ == "__main__":
    assert is_valid("()[]{}") == True
    assert is_valid("(]") == False
    assert is_valid("([)]") == False
    assert is_valid("{[]}") == True
    print("✓ All tests passed")
