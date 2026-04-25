"""LeetCode #167 — Two Sum II - Sorted Array (Medium) | Two Pointers
INTUITION: Sorted → if sum < target move left right, if > move right left.
Time O(n), Space O(1)"""
def two_sum(numbers, target):
    l, r = 0, len(numbers) - 1
    while l < r:
        total = numbers[l] + numbers[r]
        if total == target: return [l + 1, r + 1]
        elif total < target: l += 1
        else: r -= 1
if __name__ == "__main__":
    assert two_sum([2,7,11,15], 9) == [1, 2]
    assert two_sum([2,3,4], 6) == [1, 3]
    print("✓ All tests passed")
