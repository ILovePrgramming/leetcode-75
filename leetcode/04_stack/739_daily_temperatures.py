"""
================================================================
LeetCode #739 — Daily Temperatures (Medium)
Category: Stack (Monotonic)
================================================================
PROBLEM: For each day, how many days until a warmer temperature?
INTUITION: Monotonic decreasing stack. A warmer day resolves all
    cooler days waiting on the stack.
APPROACH:
    1. Stack of indices (decreasing temps).
    2. For each day i: while stack non-empty and temp[i] > temp[top],
       pop j, answer[j] = i − j.
    3. Push i.
COMPLEXITY: Time O(n), Space O(n)
================================================================
"""
def daily_temperatures(temperatures):
    n = len(temperatures)
    answer = [0] * n
    stack = []
    for i, t in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer

if __name__ == "__main__":
    assert daily_temperatures([73,74,75,71,69,72,76,73]) == [1,1,4,2,1,1,0,0]
    print("✓ All tests passed")
