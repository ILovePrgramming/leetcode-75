"""
================================================================
LeetCode #150 — Evaluate Reverse Polish Notation (Medium)
Category: Stack
================================================================
PROBLEM: Evaluate arithmetic in RPN.
INTUITION: Push operands. On operator: pop two, compute, push result.
COMPLEXITY: Time O(n), Space O(n)
================================================================
"""
def eval_rpn(tokens):
    stack = []
    for t in tokens:
        if t in '+-*/':
            b, a = stack.pop(), stack.pop()
            if t == '+': stack.append(a + b)
            elif t == '-': stack.append(a - b)
            elif t == '*': stack.append(a * b)
            else: stack.append(int(a / b))  # truncate toward zero
        else:
            stack.append(int(t))
    return stack[0]

if __name__ == "__main__":
    assert eval_rpn(["2","1","+","3","*"]) == 9
    assert eval_rpn(["4","13","5","/","+"]) == 6
    print("✓ All tests passed")
