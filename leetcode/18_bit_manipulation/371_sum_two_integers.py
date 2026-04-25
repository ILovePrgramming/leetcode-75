"""LeetCode #371 — Sum of Two Integers (Medium) | Bit Manipulation
INTUITION: XOR = sum without carry. AND + left shift = carry. Repeat.
    Use 32-bit mask for Python's arbitrary precision ints.
Time O(1), Space O(1)"""
def get_sum(a, b):
    MASK = 0xFFFFFFFF
    MAX = 0x7FFFFFFF
    a &= MASK
    b &= MASK
    while b:
        carry = (a & b) & MASK
        a = (a ^ b) & MASK
        b = (carry << 1) & MASK
    return a if a <= MAX else ~(a ^ MASK)
if __name__ == "__main__":
    assert get_sum(1, 2) == 3
    assert get_sum(-1, 1) == 0
    print("✓ All tests passed")
