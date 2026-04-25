"""LeetCode #191 — Number of 1 Bits (Easy) | Bit Manipulation
INTUITION: n & (n-1) clears lowest set bit. Count until 0. Time O(bits), Space O(1)"""
def hamming_weight(n):
    count = 0
    while n: n &= n - 1; count += 1
    return count
if __name__ == "__main__":
    assert hamming_weight(11) == 3; assert hamming_weight(128) == 1
    print("✓ All tests passed")
